"""Read-only release ZIP inventory; filename hints are not proof of unused code."""
import collections
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def inventory(path):
    totals = collections.defaultdict(lambda: {'entries': 0, 'stored_bytes': 0, 'expanded_bytes': 0})
    review = []
    with zipfile.ZipFile(path) as apk:
        entries = [i for i in apk.infolist() if not i.is_dir()]
        for info in entries:
            name = info.filename
            category = ('dex' if name.endswith('.dex') else
                        'native' if name.startswith('lib/') else
                        'resources' if name.startswith('res/') or name == 'resources.arsc' else
                        'assets' if name.startswith('assets/') else 'metadata/other')
            row = totals[category]
            row['entries'] += 1
            row['stored_bytes'] += info.compress_size
            row['expanded_bytes'] += info.file_size
            parts = set(name.lower().split('/'))
            if parts.intersection({'.git', '__pycache__', 'node_modules', 'test', 'tests', 'website'}) or name.lower().endswith(('.java', '.kt', '.zip', '.apk', '.jks', '.keystore', '.log', '.ds_store')):
                review.append({'name': name, 'expanded_bytes': info.file_size})
        native = [{'name': i.filename, 'expanded_bytes': i.file_size} for i in entries if i.filename.startswith('lib/')]
        return {
            'apk_bytes': Path(path).stat().st_size,
            'apk_sha256': hashlib.sha256(Path(path).read_bytes()).hexdigest(),
            'entries': len(entries), 'categories': dict(totals),
            'native_libraries': native,
            'largest_entries': [{'name': i.filename, 'stored_bytes': i.compress_size, 'expanded_bytes': i.file_size}
                                for i in sorted(entries, key=lambda i: i.compress_size, reverse=True)[:25]],
            'review_only_filename_hints': review,
            'note': 'Inventory only, not a reachability analysis. ZIP stored bytes exclude headers/signing block. Metadata/licenses and baseline profiles are not presumed disposable.'
        }


if __name__ == '__main__':
    result = json.dumps(inventory(sys.argv[1]), indent=2)
    Path(sys.argv[2]).write_text(result + '\n')
    print(result)
