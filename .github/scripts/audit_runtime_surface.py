#!/usr/bin/env python3
"""Regression guard for the mobile source surface, not a third-party/OS security audit."""
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def audit(root):
    root = Path(root)
    mobile = root / "smarttubetv/src/stmobile"
    failures = []
    java_count = xml_count = 0
    forbidden = re.compile(
        r"\b(?:mUiTest|mComposeUiTest|NetPath|LaunchMilestones|DiagnosticLog|DiagnosticRedactor|NetworkDiagnostics|"
        r"BenchTicker|OpenPhaseLog|VideoRungLog|Media3DebugInfoManager|DebugMediaShaper|"
        r"DebugHostBlackhole|DebugBotWall|SourceBuildTiming|TimingListener)\b|"
        r"\b(?:setContentDescription|setImportantForAccessibility|setAccessibilityDelegate|"
        r"setAccessibilityLiveRegion|setAccessibilityPaneTitle|announceForAccessibility|"
        r"sendAccessibilityEvent|performAccessibilityAction|onInitializeAccessibilityNodeInfo|"
        r"onInitializeAccessibilityEvent|getDebugSystemProperty|printStackTrace)\s*\(|"
        r"\b(?:android\.util\.Log|Log)\.(?:d|v|i|w|e|wtf)\s*\("
    )
    # Token-shaped literals protect URLs and comment-looking text inside Java strings.
    tokens = re.compile(r'"(?:\\.|[^"\\])*"|\'(?:\\.|[^\'\\])*\'|//[^\n]*|/\*.*?\*/', re.S)
    for path in (mobile / "java").rglob("*.java"):
        java_count += 1
        code = tokens.sub(lambda m: " " if m[0].startswith(("//", "/*")) else m[0], path.read_text())
        for hit in forbidden.finditer(code):
            failures.append(f"{path.relative_to(root)}: forbidden runtime hook {hit[0]}")
    android = "{http://schemas.android.com/apk/res/android}"
    attributes = {android + key for key in (
        "contentDescription", "importantForAccessibility", "accessibilityLiveRegion",
        "accessibilityHeading", "accessibilityPaneTitle", "screenReaderFocusable",
        "accessibilityTraversalBefore", "accessibilityTraversalAfter",
    )}
    for path in (mobile / "res").rglob("*.xml"):
        xml_count += 1
        for node in ET.parse(path).iter():
            for key in attributes.intersection(node.attrib):
                failures.append(f"{path.relative_to(root)}: custom accessibility attribute {key}")
    for name in ("benchmark",):
        if (root / "smarttubetv/src" / name).exists():
            failures.append(f"retired {name} source set exists")
    for name in ("DiagnosticLog", "DiagnosticRedactor", "NetPath"):
        if list((root / "common/src/main/java").rglob(name + ".java")):
            failures.append(f"retired shared class {name} exists")
    scheduler = mobile / "java/com/newtube/mobile/FirstFrameTasks.java"
    session = root / "common/src/main/java/com/liskovsoft/smartyoutubetv2/common/misc/PlaybackSession.java"
    for path, required in ((scheduler, ("runAfterFirstFrame", "removeOnDrawListener")),
                           (session, ("OpenSettle.onOpenStarted()", "OpenSettle.onOpenSettled", "networkId"))):
        text = path.read_text()
        for token in required:
            if token not in text:
                failures.append(f"{path.relative_to(root)}: missing functional gate {token}")
    if failures:
        raise AssertionError("\n".join(failures))
    return java_count, xml_count


if __name__ == "__main__":
    java, xml = audit(sys.argv[1] if len(sys.argv) > 1 else ".")
    print(f"Runtime-surface audit passed: {java} mobile Java files, {xml} mobile XML files")
