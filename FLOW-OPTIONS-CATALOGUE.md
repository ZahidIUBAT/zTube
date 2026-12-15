# Flow: detailed settings and section catalogue

Reviewed revision: `e8f159aa2f604e8c49da8bae612a48f1655593a5`. Companion to `FLOW-FEATURE-REVIEW.md`.

This is a source catalogue, not a device-verified list. It enumerates named static setting declarations, then adds runtime-generated categories and non-settings screens. Conditional entries, status rows and editor-only fields are retained and labelled where the source declares availability. Some options reveal secondary dialogs; this is not an enumeration of every numeric slider value or translated label. A declaration is not proof that every device/build exposes it.

## Equalizer

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Spatial sound | Widens stereo on any headphones | No explicit per-entry restriction | [`spatialSound`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/equalizer/EqualizerIndex.kt#L9) |

## About

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Changelog | See linked declaration and its screen. | No explicit per-entry restriction | [`changelog`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L24) |
| Website | See linked declaration and its screen. | No explicit per-entry restriction | [`website`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L25) |
| GitHub | See linked declaration and its screen. | No explicit per-entry restriction | [`github`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L26) |
| Reddit | See linked declaration and its screen. | No explicit per-entry restriction | [`reddit`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L27) |
| Creator | See linked declaration and its screen. | No explicit per-entry restriction | [`creator`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L28) |
| License | See linked declaration and its screen. | No explicit per-entry restriction | [`license`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L29) |
| NewPipe Extractor | See linked declaration and its screen. | No explicit per-entry restriction | [`newPipe`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L30) |
| Open source notices | See linked declaration and its screen. | No explicit per-entry restriction | [`notices`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L31) |
| Device Info | See linked declaration and its screen. | No explicit per-entry restriction | [`deviceInfo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AboutIndex.kt#L32) |

## Appearance

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| App Icon | Customize your launcher icon | NotOnTv | [`appIcon`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L11) |
| Interface mode | Choose automatic, mobile, or TV layout | No explicit per-entry restriction | [`interfaceMode`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L21) |
| Home Display Mode | Other feeds follow it until you switch theirs | No explicit per-entry restriction | [`homeViewMode`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L30) |
| Cards per row | Auto fits your screen. Pick a number to fix it. | No explicit per-entry restriction | [`homeColumns`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L38) |
| Music artwork size | Size of album art and cards on music pages | No explicit per-entry restriction | [`musicArtworkSize`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L46) |
| Library previews | Show a row of items under each Library section | No explicit per-entry restriction | [`libraryPreviews`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L54) |
| Separate video and music playlists | Show them as two entries in Library | No explicit per-entry restriction | [`separatePlaylists`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L62) |
| Playlist cards | Show compact playlists as cards | No explicit per-entry restriction | [`playlistCards`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L70) |
| Show app logo icon | Show the Flow logo in the Home top bar | NotOnTv | [`appLogo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L79) |
| Profile in the top bar | Switch profiles from every main tab | NotOnTv | [`topBarProfile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L88) |
| Hide top bar on scroll | On Home, Subscriptions and Music | NotOnTv | [`topBarHideOnScroll`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L98) |
| Card style | Full width takes the corners off video thumbnails | NotOnTv | [`videoCardStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L108) |
| Settings in the profile menu | Hide the settings icon and open Settings from your profile | NotOnTv | [`settingsInProfileMenu`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L118) |
| Notifications button | Show the bell in the top bar | NotOnTv | [`topBarNotifications`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L128) |
| Show group on channel avatars | Label avatars with their subscription group | No explicit per-entry restriction | [`groupBadges`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L138) |
| Video card like & dislike buttons | Like and dislike buttons on cards to tune your feed | No explicit per-entry restriction | [`cardLikeButtons`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L146) |
| Show watch progress | A bar on thumbnails showing how much you watched | No explicit per-entry restriction | [`cardWatchProgress`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L154) |
| Video card mark as watched button | An eye button on cards to mark videos as watched | No explicit per-entry restriction | [`cardMarkWatched`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L162) |
| Gradient loading placeholders | Tint placeholders with your theme or the video's colors | No explicit per-entry restriction | [`skeletonGradient`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L171) |
| Loading animation | See linked declaration and its screen. | No explicit per-entry restriction | [`loadingAnimation`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L180) |
| Scrolling text | Scroll long titles and names. Turn off on slower devices | No explicit per-entry restriction | [`marquee`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L188) |
| Classic loading indicator | Use the spinning circle instead of the shape-shifting indicator | No explicit per-entry restriction | [`classicLoadingIndicator`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L197) |
| Vibration | Vibrate lightly on taps and gestures | NotOnTv | [`haptics`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L206) |
| Ignore system setting | Vibrate even when touch feedback is off | NotOnTv | [`hapticsIgnoreSystem`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L216) |
| Highlight new settings | Mark settings added in an update with a dot | No explicit per-entry restriction | [`highlightNewSettings`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L226) |
| Keep the dot for | See linked declaration and its screen. | No explicit per-entry restriction | [`highlightNewSettingsDays`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L234) |

## NavigationBar

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Home tab | See linked declaration and its screen. | No explicit per-entry restriction | [`home`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L290) |
| Shorts tab in navigation | See linked declaration and its screen. | No explicit per-entry restriction | [`shorts`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L291) |
| Music tab in navigation | See linked declaration and its screen. | No explicit per-entry restriction | [`music`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L292) |
| Search tab in navigation | See linked declaration and its screen. | No explicit per-entry restriction | [`search`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L293) |
| Hide search button in top bars | The Search tab replaces it | No explicit per-entry restriction | [`hideTopSearch`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L294) |
| Explore tab in navigation | See linked declaration and its screen. | No explicit per-entry restriction | [`explore`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L304) |
| Downloads tab in navigation | See linked declaration and its screen. | No explicit per-entry restriction | [`downloads`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L305) |
| Local media tab in navigation | See linked declaration and its screen. | No explicit per-entry restriction | [`localMedia`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L306) |
| Hide navigation bar on scroll | Hide the navigation bar while scrolling down | No explicit per-entry restriction | [`hideOnScroll`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L307) |
| Show navigation bar on Search | Keep the bar on the Search screen | No explicit per-entry restriction | [`showOnSearch`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L316) |
| Bar style | Full width, or floating above the page | No explicit per-entry restriction | [`style`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L325) |
| Tab labels | Names under the icons in the bottom bar | No explicit per-entry restriction | [`labels`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L334) |
| When you scroll | Hide the bar, or shrink it to the open tab | No explicit per-entry restriction | [`scroll`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L343) |
| Mini player beside the bubble | While the bar is shrunk, the mini player moves into its row | No explicit per-entry restriction | [`miniBeside`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L353) |
| Drag to switch tabs | Slide along the floating bar to move between tabs | No explicit per-entry restriction | [`scrub`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L363) |
| Icon pop | The tab icon bounces when you open it | No explicit per-entry restriction | [`iconPop`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L373) |
| Show navigation bar on other pages | Keep the bar on channels, playlists and other pages | No explicit per-entry restriction | [`showOnOtherPages`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L383) |
| Tab order and default | Drag to reorder. Choose the tab Flow opens on. | No explicit per-entry restriction | [`order`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L392) |

## Theme

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Follow system | Match your device's light or dark mode | No explicit per-entry restriction | [`followSystem`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L427) |
| Light mode theme | See linked declaration and its screen. | No explicit per-entry restriction | [`lightModeTheme`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L435) |
| Dark mode theme | See linked declaration and its screen. | No explicit per-entry restriction | [`darkModeTheme`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L442) |
| Dark mode style | See linked declaration and its screen. | No explicit per-entry restriction | [`darkModeStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L449) |
| Theme style | See linked declaration and its screen. | No explicit per-entry restriction | [`style`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L457) |
| Palettes | See linked declaration and its screen. | No explicit per-entry restriction | [`palettes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L464) |
| Material You | Colours drawn from your wallpaper on Android 12 and newer. | MinSdk | [`materialYou`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L471) |

## CustomTheme

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Create theme | See linked declaration and its screen. | No explicit per-entry restriction | [`create`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L497) |
| Import | See linked declaration and its screen. | No explicit per-entry restriction | [`import`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L498) |
| Theme name | See linked declaration and its screen. | No explicit per-entry restriction | [`name`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L500) |
| Palette to edit | See linked declaration and its screen. | No explicit per-entry restriction | [`variant`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L507) |

## DateTime

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Time display | See linked declaration and its screen. | No explicit per-entry restriction | [`mode`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L522) |
| Exact date format | See linked declaration and its screen. | No explicit per-entry restriction | [`format`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L528) |
| Lists & cards | See linked declaration and its screen. | No explicit per-entry restriction | [`listsOverride`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L534) |
| Watch page | See linked declaration and its screen. | No explicit per-entry restriction | [`watchOverride`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L541) |
| Description | See linked declaration and its screen. | No explicit per-entry restriction | [`descriptionOverride`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L548) |

## Font

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Font | See linked declaration and its screen. | No explicit per-entry restriction | [`font`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L562) |
| Choose a font file | See linked declaration and its screen. | No explicit per-entry restriction | [`customFile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/AppearanceIndex.kt#L569) |

## Backup

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Schedule | See linked declaration and its screen. | No explicit per-entry restriction | [`schedule`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BackupIndex.kt#L48) |
| Backup Type | See linked declaration and its screen. | No explicit per-entry restriction | [`type`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BackupIndex.kt#L49) |
| Backup Folder | See linked declaration and its screen. | No explicit per-entry restriction | [`folder`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BackupIndex.kt#L50) |
| Last Backup | See linked declaration and its screen. | No explicit per-entry restriction | [`lastRun`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BackupIndex.kt#L51) |
| Back Up Now | See linked declaration and its screen. | No explicit per-entry restriction | [`backUpNow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BackupIndex.kt#L52) |

## Buffer

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Performance Profile | See linked declaration and its screen. | No explicit per-entry restriction | [`profile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L11) |
| Minimum buffer | See linked declaration and its screen. | No explicit per-entry restriction | [`minBuffer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L12) |
| Maximum buffer | See linked declaration and its screen. | No explicit per-entry restriction | [`maxBuffer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L14) |
| Buffer before playback starts | See linked declaration and its screen. | No explicit per-entry restriction | [`startBuffer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L16) |
| Buffer after a stall | See linked declaration and its screen. | No explicit per-entry restriction | [`rebuffer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L18) |
| Cache size | How much video and music Flow keeps on disk | No explicit per-entry restriction | [`cacheSize`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L21) |
| Buffer ahead on disk | Saves what comes next to the video cache | No explicit per-entry restriction | [`diskReadAhead`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L30) |
| Only on Wi-Fi | Not on mobile data or metered networks | No explicit per-entry restriction | [`diskReadAheadUnmeteredOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/BufferIndex.kt#L37) |

## ChannelAutoDownload

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Download new uploads | See linked declaration and its screen. | No explicit per-entry restriction | [`enabled`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ChannelAutoDownloadIndex.kt#L23) |
| Quality | See linked declaration and its screen. | No explicit per-entry restriction | [`quality`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ChannelAutoDownloadIndex.kt#L24) |
| Include Shorts | See linked declaration and its screen. | No explicit per-entry restriction | [`shorts`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ChannelAutoDownloadIndex.kt#L25) |
| Only on Wi-Fi | See linked declaration and its screen. | No explicit per-entry restriction | [`wifiOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ChannelAutoDownloadIndex.kt#L26) |
| Check every | See linked declaration and its screen. | No explicit per-entry restriction | [`interval`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ChannelAutoDownloadIndex.kt#L27) |
| Channels | See linked declaration and its screen. | No explicit per-entry restriction | [`channels`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ChannelAutoDownloadIndex.kt#L28) |

## Content

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Hide members-only videos | In search, channels, Home and suggestions | No explicit per-entry restriction | [`hideMembersOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L11) |
| Enable Home Feed | Show recommendations on Home | No explicit per-entry restriction | [`homeFeed`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L19) |
| Refresh Home when reselected | Tap Home again at the top to reload it | No explicit per-entry restriction | [`refreshOnReselect`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L27) |
| Autoplay on Home | See linked declaration and its screen. | NotOnTv | [`feedAutoplay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L35) |
| Home chips | Show the row of chips above the feed | No explicit per-entry restriction | [`homeChips`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L44) |
| New videos button | Show a button when a fresher feed is ready | No explicit per-entry restriction | [`homeNewVideosButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L52) |
| Continue Watching shelf | Show a shelf of in-progress videos on the home screen. | No explicit per-entry restriction | [`continueWatching`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L60) |
| Home screen shorts shelf | Show the horizontal shorts shelf on the home screen. | No explicit per-entry restriction | [`homeShortsShelf`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L68) |
| Subscriptions on Home | Mix videos from channels you follow into Home | No explicit per-entry restriction | [`homeSubscriptions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L76) |
| Hide Watched Videos from Home | Hide videos you've watched from Home | No explicit per-entry restriction | [`hideWatchedHome`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L84) |
| Subscription videos | Show regular videos in the subscription feed | No explicit per-entry restriction | [`subsVideos`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L93) |
| Subscription shorts | Show Shorts in the subscription feed | No explicit per-entry restriction | [`subsShorts`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L101) |
| Subscriptions shorts shelf | Show a Shorts shelf in the subscription feed | No explicit per-entry restriction | [`subsShortsShelf`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L109) |
| Subscription live streams | Show live and recent streams in the feed | No explicit per-entry restriction | [`subsLive`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L117) |
| Upcoming videos | Show premieres and scheduled streams | No explicit per-entry restriction | [`subsUpcoming`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L125) |
| Posts chip | Show the Posts chip above the feed | No explicit per-entry restriction | [`subsPostsChip`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L133) |
| All chip | Off opens the feed on your first group | No explicit per-entry restriction | [`subsAllChip`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L141) |
| Ungrouped group | A chip for channels in no group | No explicit per-entry restriction | [`subsUngrouped`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L149) |
| Collaborations | Videos made with channels you follow | No explicit per-entry restriction | [`subsCollaborations`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L157) |
| Hide Watched Videos from Subscriptions | Hide videos you've watched from Subscriptions | No explicit per-entry restriction | [`hideWatchedSubs`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L165) |
| Hide Unplayable Videos from Subscriptions | Hide private, removed and restricted videos that fail to play | No explicit per-entry restriction | [`hideUnplayableSubs`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L174) |
| Refresh subscriptions at startup | Check your subscription feed when the app opens | No explicit per-entry restriction | [`subsRefreshOnStartup`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L182) |
| Refresh when opened | Off: only a pull or a tab tap refreshes | No explicit per-entry restriction | [`subsRefreshWhenOpened`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L190) |
| Checked video count | Show how many videos were checked on refresh | No explicit per-entry restriction | [`subsCheckedCount`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L198) |
| Search all of YouTube | The search button opens app search | NotOnTv | [`subsSearchGlobal`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L206) |
| Open channels on Videos | Start on Videos instead of Home | No explicit per-entry restriction | [`channelVideosTab`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L215) |
| Show Shorts | Hide Shorts everywhere. Saved Shorts and history are kept. | No explicit per-entry restriction | [`shortsContent`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L223) |
| Shorts tab on channels | Keep a channel's Shorts tab while Shorts are hidden | No explicit per-entry restriction | [`channelShortsTab`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L231) |
| Shorts in search | Keep the Shorts chip in search while Shorts are hidden | No explicit per-entry restriction | [`searchShorts`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L239) |
| Hide watched Shorts | Keep Shorts you finished out of shelves and the Shorts feed | No explicit per-entry restriction | [`hideWatchedShorts`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L247) |
| Remove watched videos | Take videos out of Watch later once you finish them | No explicit per-entry restriction | [`removeWatchedWatchLater`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L256) |
| Hide watched videos from suggestions | Keep them out of Up next and autoplay | No explicit per-entry restriction | [`hideWatchedSuggestions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L265) |
| Mark as watched when | See linked declaration and its screen. | No explicit per-entry restriction | [`watchedThreshold`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L274) |
| Count imported history as watched | Videos from a YouTube history import show as watched | No explicit per-entry restriction | [`countImportedAsWatched`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L282) |
| Personal notes | Keep private notes on channels and videos | No explicit per-entry restriction | [`notes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L291) |
| Channel notes | Show a note on the channel page | No explicit per-entry restriction | [`channelNotes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L299) |
| Video notes | Show a note in the video description | No explicit per-entry restriction | [`videoNotes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L307) |
| Share links without text | Share just the video link, without the “Check out this video” message | No explicit per-entry restriction | [`shareWithoutText`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L315) |
| Open YouTube links in Flow | Choose which links open here | No explicit per-entry restriction | [`openLinks`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L323) |
| Shared links | What a video shared to Flow does | No explicit per-entry restriction | [`sharedLinks`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L331) |
| Open keyboard on search | Focus the search field as soon as search opens | NotOnTv | [`searchKeyboard`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L339) |
| Open Explore on | The category Explore shows first | NotOnTv | [`exploreStart`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ContentIndex.kt#L348) |

## Diagnostics

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Model | See linked declaration and its screen. | No explicit per-entry restriction | [`model`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L24) |
| Android version | See linked declaration and its screen. | No explicit per-entry restriction | [`android`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L25) |
| App version | See linked declaration and its screen. | No explicit per-entry restriction | [`appVersion`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L26) |
| Copy report | See linked declaration and its screen. | No explicit per-entry restriction | [`copy`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L27) |
| Share report | See linked declaration and its screen. | No explicit per-entry restriction | [`share`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L28) |
| Reset YouTube session | See linked declaration and its screen. | No explicit per-entry restriction | [`resetSession`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L29) |
| Clear Crash Reports | See linked declaration and its screen. | No explicit per-entry restriction | [`clearCrashes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L36) |
| Record Home snapshots | See linked declaration and its screen. | No explicit per-entry restriction | [`recordSnapshots`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L37) |
| Export latest snapshot | See linked declaration and its screen. | No explicit per-entry restriction | [`exportSnapshot`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L44) |
| Read watched titles | See linked declaration and its screen. | No explicit per-entry restriction | [`titlePhrases`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiagnosticsIndex.kt#L52) |

## DiscordPresence

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Activity type | See linked declaration and its screen. | No explicit per-entry restriction | [`activityType`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L24) |
| Activity name | See linked declaration and its screen. | No explicit per-entry restriction | [`name`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L25) |
| First line | See linked declaration and its screen. | No explicit per-entry restriction | [`details`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L26) |
| Second line | See linked declaration and its screen. | No explicit per-entry restriction | [`state`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L27) |
| Cover text | See linked declaration and its screen. | No explicit per-entry restriction | [`imageText`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L28) |
| First button | See linked declaration and its screen. | No explicit per-entry restriction | [`firstButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L29) |
| Second button | See linked declaration and its screen. | No explicit per-entry restriction | [`secondButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DiscordPresenceIndex.kt#L30) |

## Downloads

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Video download location | See linked declaration and its screen. | No explicit per-entry restriction | [`videoLocation`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L34) |
| Music download location | Songs and audio-only downloads | No explicit per-entry restriction | [`musicLocation`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L35) |
| Internal Storage | See linked declaration and its screen. | No explicit per-entry restriction | [`usage`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L42) |
| Cache | See linked declaration and its screen. | No explicit per-entry restriction | [`cacheUsage`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L43) |
| Videos | See linked declaration and its screen. | No explicit per-entry restriction | [`videoCache`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L44) |
| Songs | See linked declaration and its screen. | No explicit per-entry restriction | [`songCache`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L45) |
| Artwork | See linked declaration and its screen. | No explicit per-entry restriction | [`artworkCache`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L46) |
| Other | See linked declaration and its screen. | No explicit per-entry restriction | [`otherCache`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L47) |
| Download quality | Selected first when you download | No explicit per-entry restriction | [`quickQuality`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L48) |
| Default Download Codec | See linked declaration and its screen. | No explicit per-entry restriction | [`codec`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L55) |
| Song download quality | Used for songs, albums and music playlists | No explicit per-entry restriction | [`musicQuality`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L56) |
| Download menu style | Choose how the download sheet looks | No explicit per-entry restriction | [`menuStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L63) |
| Ask every time | When off, Download uses your download quality | No explicit per-entry restriction | [`askEveryTime`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L70) |
| Download liked songs | Songs you like are saved for offline | No explicit per-entry restriction | [`autoDownloadLikes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L77) |
| Download new items in downloaded playlists | Songs and videos you add are saved for offline too | No explicit per-entry restriction | [`autoDownloadPlaylistAdditions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L84) |
| Download videos you open | Uses your default quality and codec | No explicit per-entry restriction | [`autoDownloadOpened`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L91) |
| Download over Wi-Fi only | Reduce data usage | No explicit per-entry restriction | [`wifiOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L98) |
| Subtitle file | Save captions in your subtitle language beside videos downloaded without the menu | No explicit per-entry restriction | [`subtitleFile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L105) |
| Storage summary | Show the space used and free at the top of Downloads | No explicit per-entry restriction | [`storageCard`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L112) |
| Ask before deleting | Swipe to delete skips this and can be undone | No explicit per-entry restriction | [`confirmDelete`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L119) |
| Tags for older downloads | See linked declaration and its screen. | No explicit per-entry restriction | [`retag`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L126) |
| Find earlier downloads | See linked declaration and its screen. | No explicit per-entry restriction | [`findEarlier`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L127) |
| Downloads at once | How many files download at the same time | No explicit per-entry restriction | [`concurrentDownloads`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L128) |
| Connections per file | See linked declaration and its screen. | No explicit per-entry restriction | [`threads`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L135) |
| Files access | See linked declaration and its screen. | MinSdk | [`allFilesAccess`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L136) |
| Photos & videos access | See linked declaration and its screen. | MinSdk | [`videoAccess`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L143) |
| Music & audio access | See linked declaration and its screen. | MinSdk | [`audioAccess`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/DownloadsIndex.kt#L150) |

## History

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Pause watch history | Stop saving what you watch. Deep Flow also pauses learning | No explicit per-entry restriction | [`pauseWatchHistory`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L25) |
| Save Search History | See linked declaration and its screen. | No explicit per-entry restriction | [`save`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L34) |
| Search Suggestions | See linked declaration and its screen. | No explicit per-entry restriction | [`suggestions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L35) |
| Max History Size | See linked declaration and its screen. | No explicit per-entry restriction | [`maxSize`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L36) |
| Auto-Delete History | See linked declaration and its screen. | No explicit per-entry restriction | [`autoDelete`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L37) |
| Retention Period | See linked declaration and its screen. | No explicit per-entry restriction | [`retention`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L38) |
| Clear Search History | See linked declaration and its screen. | No explicit per-entry restriction | [`clear`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HistoryIndex.kt#L39) |

## Home

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Your taste | How Flow sees you, and what shapes your feed | No explicit per-entry restriction | [`persona`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L12) |
| Deep Flow Mode | Pause learning and search history | No explicit per-entry restriction | [`deepFlow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L20) |
| Auto-disable after | See linked declaration and its screen. | No explicit per-entry restriction | [`deepFlowDuration`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L28) |
| Save to watch history | Keep watch history without teaching recommendations | No explicit per-entry restriction | [`deepFlowHistory`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L35) |
| Scrobble during Deep Flow | Keep sending listens to Last.fm, Libre.fm and ListenBrainz | No explicit per-entry restriction | [`deepFlowScrobble`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L43) |
| Show on search | A Deep Flow switch above recent searches | No explicit per-entry restriction | [`deepFlowOnSearch`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L51) |
| Check for Updates | Tap to check for the latest version | GithubOnly | [`checkForUpdates`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L59) |
| Support & Donations | Help support the development of Flow | No explicit per-entry restriction | [`support`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/HomeIndex.kt#L68) |

## Integrations

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| SponsorBlock | Skip sponsored segments | No explicit per-entry restriction | [`sponsorBlock`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L11) |
| SponsorBlock Segment Actions | See linked declaration and its screen. | No explicit per-entry restriction | [`segments`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L19) |
| Contribute to SponsorBlock | Show a button in the player to submit new segments | No explicit per-entry restriction | [`contribute`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L27) |
| Start videos with it off | Turn it on for a video from the player | No explicit per-entry restriction | [`startOff`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L36) |
| Show skip message | Shows a message when a segment is skipped | No explicit per-entry restriction | [`skipNotice`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L45) |
| Skip button style | See linked declaration and its screen. | No explicit per-entry restriction | [`skipButtonStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L54) |
| SponsorBlock User ID | See linked declaration and its screen. | No explicit per-entry restriction | [`userId`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L62) |
| DeArrow | Swap clickbait titles and thumbnails for community ones | No explicit per-entry restriction | [`deArrow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L70) |
| Use a video frame | When nothing is submitted, show a frame from the video | No explicit per-entry restriction | [`deArrowRandomFrame`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L78) |
| DeArrow thumbnails only | Never show the uploader's thumbnail | No explicit per-entry restriction | [`deArrowThumbnailsOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L86) |
| Show DeArrow Badge | Display a badge on thumbnails corrected by DeArrow | No explicit per-entry restriction | [`deArrowBadge`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L94) |
| Hide AI channels | Uses the community list AiSList | No explicit per-entry restriction | [`aiListBlock`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L102) |
| Label suspected AI channels | Marks their videos instead of hiding them | No explicit per-entry restriction | [`aiListWarn`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L111) |
| Hide AI music | Songs and albums by AI artists | No explicit per-entry restriction | [`aiMusicBlock`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L120) |
| Hidden for you | How many AI channels and artists were hidden | No explicit per-entry restriction | [`aiHidden`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L129) |
| List source | See linked declaration and its screen. | No explicit per-entry restriction | [`aiListServer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L138) |
| Music list by Soul Over AI | CC BY 4.0, changed by Flow | No explicit per-entry restriction | [`aiMusicSoulSource`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L146) |
| Music list by Spotify AI Blocker | MIT, © CennoxX | No explicit per-entry restriction | [`aiMusicBlockerSource`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L155) |
| Report from the video menu | Adds Report AI channel to video menus and the video page | No explicit per-entry restriction | [`aiReport`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L164) |
| Submitter name | See linked declaration and its screen. | No explicit per-entry restriction | [`aiReportName`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L173) |
| List by AiSList | CC BY-NC 4.0 | No explicit per-entry restriction | [`aiListSource`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L181) |
| Return YouTube Dislike | Show dislike counts from Return YouTube Dislike | No explicit per-entry restriction | [`dislikes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L190) |
| Share playback activity | Stays connected during pauses and background playback | GithubOnly | [`discord`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L197) |
| Discord account | See linked declaration and its screen. | GithubOnly | [`discordAccount`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/IntegrationsIndex.kt#L207) |

## LanguageRegion

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| App Language | See linked declaration and its screen. | No explicit per-entry restriction | [`appLanguage`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L10) |
| Content language | Language of titles, trending and recommendations | No explicit per-entry restriction | [`contentLanguage`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L17) |
| Content country | Country used for trending, charts and recommendations | No explicit per-entry restriction | [`contentCountry`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L25) |
| Original titles | Show titles and descriptions in the video's own language | No explicit per-entry restriction | [`originalTitles`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L34) |
| Translate with | See linked declaration and its screen. | No explicit per-entry restriction | [`translateWith`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L43) |
| Translation server | Not set | No explicit per-entry restriction | [`translationServer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L50) |
| Translate to | See linked declaration and its screen. | No explicit per-entry restriction | [`translateTo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LanguageRegionIndex.kt#L58) |

## LibrarySections

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Playlist swipe left | See linked declaration and its screen. | No explicit per-entry restriction | [`playlistSwipeLeft`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LibrarySectionsIndex.kt#L28) |
| Playlist swipe right | See linked declaration and its screen. | No explicit per-entry restriction | [`playlistSwipeRight`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LibrarySectionsIndex.kt#L29) |

## LocalMedia

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Hide voice notes and recordings | See linked declaration and its screen. | No explicit per-entry restriction | [`hideAppAudio`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LocalMediaIndex.kt#L23) |
| Hide audio shorter than | See linked declaration and its screen. | No explicit per-entry restriction | [`minAudio`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LocalMediaIndex.kt#L24) |
| Hidden folders | See linked declaration and its screen. | No explicit per-entry restriction | [`hiddenFolders`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/LocalMediaIndex.kt#L25) |

## Network

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Enable Proxy | See linked declaration and its screen. | No explicit per-entry restriction | [`enabled`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L25) |
| Proxy Type | See linked declaration and its screen. | No explicit per-entry restriction | [`type`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L26) |
| Skip the proxy on VPN | See linked declaration and its screen. | No explicit per-entry restriction | [`bypassOnVpn`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L27) |
| Proxy paused | See linked declaration and its screen. | No explicit per-entry restriction | [`vpnPaused`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L31) |
| Host | See linked declaration and its screen. | No explicit per-entry restriction | [`host`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L33) |
| Port | See linked declaration and its screen. | No explicit per-entry restriction | [`port`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L34) |
| Username | See linked declaration and its screen. | No explicit per-entry restriction | [`username`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L35) |
| Password | See linked declaration and its screen. | No explicit per-entry restriction | [`password`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L36) |
| Stream client | See linked declaration and its screen. | No explicit per-entry restriction | [`streamClient`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NetworkIndex.kt#L38) |

## Notifications

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Enable notifications | See linked declaration and its screen. | No explicit per-entry restriction | [`enabled`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L30) |
| New Video Check Interval | See linked declaration and its screen. | No explicit per-entry restriction | [`interval`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L31) |
| New Videos | See linked declaration and its screen. | No explicit per-entry restriction | [`newVideos`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L32) |
| Inbox | See linked declaration and its screen. | No explicit per-entry restriction | [`inbox`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L33) |
| Shorts | See linked declaration and its screen. | No explicit per-entry restriction | [`shorts`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L34) |
| Download Notifications | See linked declaration and its screen. | No explicit per-entry restriction | [`downloads`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L35) |
| Screen Time Reminders | See linked declaration and its screen. | No explicit per-entry restriction | [`reminders`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L36) |
| App Updates | See linked declaration and its screen. | GithubOnly | [`updates`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L37) |
| Show the update page at launch | See linked declaration and its screen. | GithubOnly | [`updatePageOnLaunch`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L45) |
| General Notifications | See linked declaration and its screen. | No explicit per-entry restriction | [`general`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L53) |
| System Notification Settings | See linked declaration and its screen. | No explicit per-entry restriction | [`system`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/NotificationsIndex.kt#L54) |

## PlaybackButtons

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Cast Button | Show cast button on the video player overlay | NotOnTv | [`castButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L12) |
| Sound only button | Turn the video off and on while it plays | NotOnTv | [`audioOnlyButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L21) |
| Closed Captions Button | Show CC button on the video player overlay | No explicit per-entry restriction | [`captionsButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L30) |
| Picture-in-Picture Button | Show PiP button on the video player overlay | No explicit per-entry restriction | [`pipButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L39) |
| Autoplay Toggle | Show autoplay toggle on the video player overlay | No explicit per-entry restriction | [`autoplayButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L47) |
| Sleep Timer Button | Show sleep timer button on the video player overlay | No explicit per-entry restriction | [`sleepTimerButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L55) |
| Lock Mode Button | Show a player lock button to block accidental touches | NotOnTv | [`lockButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L63) |
| Playback Speed Indicator | Show the current speed on the video player overlay | No explicit per-entry restriction | [`speedIndicator`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L72) |
| Comments Button | Open comments in a side panel in fullscreen | No explicit per-entry restriction | [`commentsButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L80) |
| SponsorBlock Button | Shown when SponsorBlock is on and the video has segments | No explicit per-entry restriction | [`sponsorBlockButton`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L88) |
| Previous and Next Buttons | Show previous and next video buttons on the video player overlay | No explicit per-entry restriction | [`nextPrevButtons`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackButtonsIndex.kt#L96) |

## PlaybackCrossfade

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Crossfade | Blend the end of a song into the next | No explicit per-entry restriction | [`crossfade`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L10) |
| Fade length | See linked declaration and its screen. | No explicit per-entry restriction | [`crossfadeDuration`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L19) |
| Fade when a song ends | Blend into the next song by itself | No explicit per-entry restriction | [`crossfadeOnAutoAdvance`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L28) |
| Fade when you skip | Blend into the song you skip to | No explicit per-entry restriction | [`crossfadeOnManualSkip`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L37) |
| Keep albums gapless | No crossfade between tracks of the same album | No explicit per-entry restriction | [`crossfadeKeepAlbums`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L46) |
| Fade curve | See linked declaration and its screen. | No explicit per-entry restriction | [`crossfadeCurve`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L55) |
| Pause between songs | See linked declaration and its screen. | No explicit per-entry restriction | [`trackGap`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L63) |
| No pause within an album | Songs of the same album play straight on | No explicit per-entry restriction | [`trackGapKeepAlbums`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L71) |
| Fade on pause and play | Fade out when you pause, fade in when you play | No explicit per-entry restriction | [`pauseFade`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L81) |
| Pause fade length | See linked declaration and its screen. | No explicit per-entry restriction | [`pauseFadeDuration`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L90) |
| Crossfade on seek | Blend into the new spot when you seek in a song | No explicit per-entry restriction | [`seekCrossfade`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L99) |
| Seek crossfade length | See linked declaration and its screen. | No explicit per-entry restriction | [`seekCrossfadeDuration`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackCrossfadeIndex.kt#L108) |

## PlaybackGestures

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Double-Tap Seek Duration | See linked declaration and its screen. | NotOnTv | [`doubleTapSeek`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L11) |
| Seek Zone Width | See linked declaration and its screen. | NotOnTv | [`seekZoneWidth`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L20) |
| Wait for double tap | Show the controls after a short pause, so a double tap never flashes them | NotOnTv | [`waitForDoubleTap`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L29) |
| Seek indicator | How double-tap seeking shows on the video | NotOnTv | [`seekIndicator`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L39) |
| Brightness Gesture | Swipe the left edge in fullscreen to adjust brightness | NotOnTv | [`brightnessGesture`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L49) |
| Remember Brightness | Keep your last brightness for the next video | NotOnTv | [`rememberBrightness`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L59) |
| Volume Gesture | Swipe the right edge in fullscreen to adjust volume | NotOnTv | [`volumeGesture`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L68) |
| Allow extra volume boost | Let the volume swipe go past the system maximum | NotOnTv | [`volumeBoost`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L78) |
| Speed swipe | See linked declaration and its screen. | NotOnTv | [`speedSwipe`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L87) |
| Slide while holding | Slide sideways during a hold to change its speed | NotOnTv | [`holdSpeedSlide`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L96) |
| Two-finger swipe for speed | Swipe up or down with two fingers in fullscreen | NotOnTv | [`twoFingerSpeedSwipe`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L106) |
| Speed step | See linked declaration and its screen. | NotOnTv | [`speedSwipeStep`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L116) |
| Seek Gesture | Swipe sideways on the video to seek | NotOnTv | [`seekGesture`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L124) |
| Swipe up for more videos | Swipe up in fullscreen to see related videos | NotOnTv | [`moreVideosGesture`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L134) |
| Two-finger double tap for chapters | Double tap with two fingers to jump to the next or previous chapter | NotOnTv | [`chapterSkipGesture`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L144) |
| Controls While Loading | Show controls before the video finishes loading | No explicit per-entry restriction | [`controlsWhileLoading`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackGesturesIndex.kt#L154) |

## Playback

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Background Play | Continue playing when app is in background | No explicit per-entry restriction | [`backgroundPlay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L11) |
| Keep playing after closing Flow | Playback continues when you swipe Flow away from recent apps | No explicit per-entry restriction | [`keepPlayingAfterSwipe`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L19) |
| Start videos paused | Open a video without playing it until you press play | No explicit per-entry restriction | [`startPaused`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L27) |
| Open videos in fullscreen | A video you open starts in fullscreen | No explicit per-entry restriction | [`openFullscreen`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L36) |
| Tilt for fullscreen | Turn sideways for fullscreen, even with rotation locked | NotOnTv | [`tiltFullscreen`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L44) |
| Autoplay related videos | Play a suggested video when nothing is queued | No explicit per-entry restriction | [`autoplay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L54) |
| Autoplay queued videos | Play the next video in a playlist or Watch Later | No explicit per-entry restriction | [`queueAutoplay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L63) |
| Autoplay delay | See linked declaration and its screen. | No explicit per-entry restriction | [`autoplayCountdown`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L72) |
| Global Video Loop | Loop all videos by default | No explicit per-entry restriction | [`loopAll`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L80) |
| Skip Silence | Skip parts with no audio | No explicit per-entry restriction | [`skipSilence`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L88) |
| Play During Calls | Keep playing during phone and app calls | No explicit per-entry restriction | [`playDuringCalls`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L96) |
| Pause video when muted | Resume when the volume comes back | No explicit per-entry restriction | [`pauseVideoWhenMuted`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L104) |
| Rewind on resume | Jump back when a paused video plays again | No explicit per-entry restriction | [`resumeRewind`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L112) |
| Minimum pause | Rewind only after a pause this long | No explicit per-entry restriction | [`resumeRewindMinPause`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L120) |
| Remember Playback Speed | Apply the last used playback speed to videos | No explicit per-entry restriction | [`rememberSpeed`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L128) |
| Play music at normal speed | Music videos start at 1x | No explicit per-entry restriction | [`musicNormalSpeed`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L136) |
| Remember speed per channel | Each channel starts at the speed you last chose | No explicit per-entry restriction | [`speedPerChannel`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L144) |
| Custom Playback Speeds | Set your own speed presets for the player | No explicit per-entry restriction | [`customSpeeds`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L152) |
| Speed Presets | See linked declaration and its screen. | No explicit per-entry restriction | [`speedPresets`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L160) |
| Speed Slider Mode | Use a continuous slider to set any playback speed | No explicit per-entry restriction | [`speedSlider`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L168) |
| Long-press Playback Speed | See linked declaration and its screen. | NotOnTv | [`longPressSpeed`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L176) |
| Normalize volume | Turn loud videos down to the same level, like youtube.com | No explicit per-entry restriction | [`normalizeVolume`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L185) |
| Stable volume | Even out loud and quiet parts | No explicit per-entry restriction | [`stableVolume`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L193) |
| Auto Picture-in-Picture | Switch to picture-in-picture when you leave the app | No explicit per-entry restriction | [`autoPip`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L201) |
| Continue Watching Mini Player | Automatically pop up the last watched video | No explicit per-entry restriction | [`continueWatchingMiniPlayer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L209) |
| Minimize to audio bar | Collapsed videos keep playing as sound only | No explicit per-entry restriction | [`minimizeToAudioBar`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L217) |
| Tapping the audio bar | See linked declaration and its screen. | No explicit per-entry restriction | [`audioBarTap`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L225) |
| Show restored music mini player | Show your last music session after it's restored | No explicit per-entry restriction | [`restoreMusicMiniPlayer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L232) |
| Open the full player for new songs | Off keeps a new song in the mini player | No explicit per-entry restriction | [`openMusicPlayerOnPlay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L240) |
| Preferred Audio Language | See linked declaration and its screen. | No explicit per-entry restriction | [`audioLanguage`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L248) |
| Preferred Subtitle Language | See linked declaration and its screen. | No explicit per-entry restriction | [`subtitleLanguage`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L255) |
| Turn Captions On Automatically | Turn on captions in your preferred language | No explicit per-entry restriction | [`autoCaptions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L263) |
| Show related videos | Display related videos below the video player | No explicit per-entry restriction | [`relatedVideos`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L272) |
| Playlists and Shorts in related | Show playlists, Mixes and Shorts among related videos | No explicit per-entry restriction | [`relatedCollections`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L280) |
| Related Video Card Style | Choose how related videos appear in the player panel | No explicit per-entry restriction | [`relatedCardStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L289) |
| Video Title Lines | How many lines to show for video titles in the player | No explicit per-entry restriction | [`titleLines`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L297) |
| Hashtags above the title | The tags or place shown over a video title | No explicit per-entry restriction | [`hashtagsAboveTitle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L305) |
| Action buttons | Choose and order the buttons under a video | NotOnTv | [`watchActions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L314) |
| Comments | Show comments under videos | No explicit per-entry restriction | [`comments`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L324) |
| Comments preview | Show the latest comment inside the comments card | No explicit per-entry restriction | [`commentsPreview`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L332) |
| GIFs in comments | Show GIFs people attach to comments | No explicit per-entry restriction | [`commentGifs`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L340) |
| GIFs on Wi-Fi only | Tap to load them on mobile data | No explicit per-entry restriction | [`commentGifsWifiOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L348) |
| Live chat | Show chat on live streams and their replays | No explicit per-entry restriction | [`liveChat`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L356) |
| Endless radio | Add similar songs when the queue ends | No explicit per-entry restriction | [`endlessRadio`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L364) |
| Mix in similar songs | Endless radio adds songs other listeners pair with this one | No explicit per-entry restriction | [`similarMix`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L372) |
| Pause music when muted | Resume when the volume comes back | No explicit per-entry restriction | [`pauseMusicWhenMuted`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L380) |
| Normalize volume | Level every track to the YouTube Music loudness target | No explicit per-entry restriction | [`musicNormalizeVolume`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L388) |
| Resume podcasts and long tracks | Start tracks over 10 minutes where you left off | No explicit per-entry restriction | [`musicResume`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L396) |
| Resume from headphones | A Play button on headphones restarts your last songs | No explicit per-entry restriction | [`resumeFromHeadphones`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L404) |
| Speed swipe | Swipe up or down on the left side of the player | NotOnTv | [`musicSpeedSwipe`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L412) |
| Volume swipe | Swipe up or down on the right side of the player | NotOnTv | [`musicVolumeSwipe`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L421) |
| Song and video switch | Switch between a song and its music video in the player | No explicit per-entry restriction | [`musicVideoSwitch`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L430) |
| Lock screen player | Shows the cover and controls when you lock the phone during music | NotOnTv | [`lockScreenPlayer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackIndex.kt#L438) |

## PlaybackLyrics

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Lyrics on lock screen | Shows the current line as the song title, also to other apps | No explicit per-entry restriction | [`lyricsOnLockScreen`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackLyricsIndex.kt#L10) |
| Lyrics in mini player | Show the line being sung in place of the artist | No explicit per-entry restriction | [`lyricsInMiniPlayer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackLyricsIndex.kt#L18) |
| Lock screen lyrics timing | Move lines earlier if they feel late | No explicit per-entry restriction | [`lyricsOnLockScreenTiming`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackLyricsIndex.kt#L26) |
| Fit lyrics to music videos | Uses SponsorBlock to skip parts with no music | No explicit per-entry restriction | [`lyricsSponsorBlockTiming`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackLyricsIndex.kt#L34) |
| Load lyrics only when opened | Looks them up when you open the player or its lyrics | No explicit per-entry restriction | [`lyricsOnDemand`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackLyricsIndex.kt#L42) |
| Lyrics Provider | Choose your preferred source for song lyrics | No explicit per-entry restriction | [`lyricsProviders`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackLyricsIndex.kt#L51) |

## PlaybackShorts

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Disable Shorts Player | Play Shorts in the regular video player | No explicit per-entry restriction | [`disableShortsPlayer`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackShortsIndex.kt#L10) |
| Shorts player suggestion | Ask before opening videos under 2 minutes as Shorts | No explicit per-entry restriction | [`shortsPlayerPrompt`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackShortsIndex.kt#L18) |
| Shorts Playback Mode | See linked declaration and its screen. | No explicit per-entry restriction | [`shortsPlaybackMode`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackShortsIndex.kt#L26) |
| Shorts Background Play | Continue playing Shorts when app is in background | No explicit per-entry restriction | [`shortsBackgroundPlay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackShortsIndex.kt#L33) |
| Shorts Picture-in-Picture | Keep the Short in a floating window when you leave | No explicit per-entry restriction | [`shortsPip`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackShortsIndex.kt#L41) |
| Continue with recommendations | Keep playing recommended Shorts when a queue ends | No explicit per-entry restriction | [`shortsContinueIntoFeed`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlaybackShortsIndex.kt#L49) |

## PlayerAppearance

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Music Progress Bar Style | See linked declaration and its screen. | No explicit per-entry restriction | [`sliderStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L28) |
| Portrait Seekbar Width | See linked declaration and its screen. | No explicit per-entry restriction | [`portraitWidth`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L35) |
| Custom width | See linked declaration and its screen. | No explicit per-entry restriction | [`portraitCustom`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L36) |
| Fullscreen Seekbar Width | See linked declaration and its screen. | No explicit per-entry restriction | [`fullscreenWidth`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L43) |
| Custom width | See linked declaration and its screen. | No explicit per-entry restriction | [`fullscreenCustom`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L45) |
| Progress Bar With Hidden Controls | See linked declaration and its screen. | No explicit per-entry restriction | [`idleProgressBar`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L52) |
| Scrub Preview | See linked declaration and its screen. | No explicit per-entry restriction | [`scrubPreview`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L59) |
| Frame Step Buttons | See linked declaration and its screen. | No explicit per-entry restriction | [`frameStep`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L66) |
| Music Player Background | See linked declaration and its screen. | No explicit per-entry restriction | [`musicBackground`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L73) |
| Light in light theme | See linked declaration and its screen. | No explicit per-entry restriction | [`followLightTheme`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L75) |
| Lyrics on the cover | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsOnCover`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L83) |
| Behind the lyrics | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsBackdrop`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L90) |
| Immersive look | See linked declaration and its screen. | No explicit per-entry restriction | [`immersiveLook`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L97) |
| Full artwork | See linked declaration and its screen. | No explicit per-entry restriction | [`immersiveFullArtwork`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L105) |
| Hide the Now playing title | See linked declaration and its screen. | No explicit per-entry restriction | [`hideTitle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L113) |
| Lyric line | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricLine`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L120) |
| Tap the cover | See linked declaration and its screen. | No explicit per-entry restriction | [`musicCoverTap`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L127) |
| Hide music player artwork | See linked declaration and its screen. | No explicit per-entry restriction | [`hideMusicArtwork`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L129) |
| Animated artwork | See linked declaration and its screen. | No explicit per-entry restriction | [`animatedArtwork`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L136) |
| Animated artwork source | See linked declaration and its screen. | No explicit per-entry restriction | [`animatedArtworkSource`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L143) |
| Try first | See linked declaration and its screen. | No explicit per-entry restriction | [`animatedArtworkFirst`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L151) |
| Animated artwork on Wi-Fi only | See linked declaration and its screen. | No explicit per-entry restriction | [`animatedArtworkWifiOnly`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L158) |
| Animated artwork quality | See linked declaration and its screen. | No explicit per-entry restriction | [`animatedArtworkQuality`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L166) |
| Artwork colors on controls | See linked declaration and its screen. | No explicit per-entry restriction | [`artworkControlColors`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L174) |
| Control colors | See linked declaration and its screen. | No explicit per-entry restriction | [`plainControlColors`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L181) |
| Button style | See linked declaration and its screen. | No explicit per-entry restriction | [`musicButtonStyle`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L188) |
| Split buttons | See linked declaration and its screen. | No explicit per-entry restriction | [`splitTransport`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L195) |
| Player buttons | See linked declaration and its screen. | No explicit per-entry restriction | [`playerButtons`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L203) |
| Mini player cover | See linked declaration and its screen. | No explicit per-entry restriction | [`miniCoverShape`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L210) |
| Cover motion | See linked declaration and its screen. | No explicit per-entry restriction | [`miniCoverMotion`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L217) |
| Cover shapes | See linked declaration and its screen. | No explicit per-entry restriction | [`miniCoverShapes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L224) |
| When paused | See linked declaration and its screen. | No explicit per-entry restriction | [`miniCoverPausedShape`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L231) |
| Bar progress | See linked declaration and its screen. | No explicit per-entry restriction | [`miniBarProgress`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L238) |
| Ring around the cover | See linked declaration and its screen. | No explicit per-entry restriction | [`miniCoverRing`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L245) |
| Background | See linked declaration and its screen. | No explicit per-entry restriction | [`miniBackground`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L252) |
| Buttons | See linked declaration and its screen. | No explicit per-entry restriction | [`miniButtons`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L259) |
| Tap the cover | See linked declaration and its screen. | No explicit per-entry restriction | [`miniCoverTap`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L266) |
| Long press | See linked declaration and its screen. | No explicit per-entry restriction | [`miniLongPress`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L268) |
| Queue swipe left | See linked declaration and its screen. | NotOnTv | [`queueSwipeLeft`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L270) |
| Queue swipe right | See linked declaration and its screen. | NotOnTv | [`queueSwipeRight`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L278) |
| Adaptive Player Size | See linked declaration and its screen. | No explicit per-entry restriction | [`adaptiveSize`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L286) |
| Zoom to fill in fullscreen | See linked declaration and its screen. | No explicit per-entry restriction | [`fullscreenZoomToFill`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L293) |
| Scroll the player away | See linked declaration and its screen. | No explicit per-entry restriction | [`scrollAway`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L300) |
| Ambient mode | See linked declaration and its screen. | No explicit per-entry restriction | [`ambientMode`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L307) |
| Ambient glow | See linked declaration and its screen. | No explicit per-entry restriction | [`ambientGlow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L314) |
| Immersive glow | See linked declaration and its screen. | No explicit per-entry restriction | [`immersiveGlow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L321) |
| Dim while scrolling | See linked declaration and its screen. | No explicit per-entry restriction | [`immersiveScrollDim`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L328) |
| Glow in battery saver | See linked declaration and its screen. | No explicit per-entry restriction | [`glowInBatterySaver`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L335) |
| Ambient motion | See linked declaration and its screen. | No explicit per-entry restriction | [`ambientMotion`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L342) |
| Colors from the thumbnail | See linked declaration and its screen. | No explicit per-entry restriction | [`videoArtworkColors`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L349) |
| Grouped quality selector | See linked declaration and its screen. | No explicit per-entry restriction | [`groupedQuality`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L356) |
| Show paid promotion label | See linked declaration and its screen. | No explicit per-entry restriction | [`paidPromotion`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L363) |
| Gesture overlay style | See linked declaration and its screen. | NotOnTv | [`gestureOverlay`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L370) |
| Side panel width | See linked declaration and its screen. | No explicit per-entry restriction | [`sidePanelWidth`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L378) |
| Shorts player UI | See linked declaration and its screen. | No explicit per-entry restriction | [`shortsUi`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L385) |
| Mini Player Size | See linked declaration and its screen. | No explicit per-entry restriction | [`miniPlayerSize`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L392) |
| Show Skip Buttons | See linked declaration and its screen. | No explicit per-entry restriction | [`miniPlayerSkip`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L393) |
| Show Next/Prev Buttons | See linked declaration and its screen. | No explicit per-entry restriction | [`miniPlayerNextPrev`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L395) |
| Swipe left | See linked declaration and its screen. | NotOnTv | [`miniBarSwipeLeft`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L403) |
| Swipe right | See linked declaration and its screen. | NotOnTv | [`miniBarSwipeRight`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L411) |
| Lyrics animation | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsAnimation`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L420) |
| Held-note glow | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsGlow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L422) |
| Blur other lines | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsBlurOtherLines`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L424) |
| Background | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsBackground`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L431) |
| Alignment | See linked declaration and its screen. | No explicit per-entry restriction | [`lyricsAlignment`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/PlayerAppearanceIndex.kt#L433) |

## Profiles

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Add profile | Each profile keeps its own feed, history and settings | No explicit per-entry restriction | [`add`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ProfilesIndex.kt#L9) |
| Ask who's watching | With two or more profiles, choose one when the app opens | TvOnly | [`askWhosWatching`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ProfilesIndex.kt#L19) |

## Quality

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| On Wi-Fi | See linked declaration and its screen. | No explicit per-entry restriction | [`videoWifi`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L30) |
| On mobile data | See linked declaration and its screen. | No explicit per-entry restriction | [`videoMobile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L31) |
| Metered Wi-Fi uses mobile data quality | Hotspots and networks marked metered in Android | No explicit per-entry restriction | [`meteredWifi`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L33) |
| Remember video quality | A quality picked in the player becomes the default | No explicit per-entry restriction | [`rememberVideo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L41) |
| Lower quality in mini player and PiP | Auto uses up to 480p while the video is small | No explicit per-entry restriction | [`lowerWhenSmall`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L49) |
| Limit to 30 fps | Saves data and battery on older phones | No explicit per-entry restriction | [`limitFrameRate`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L57) |
| Preferred codec | See linked declaration and its screen. | No explicit per-entry restriction | [`codec`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L65) |
| Fallback Codec | See linked declaration and its screen. | No explicit per-entry restriction | [`fallbackCodec`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L73) |
| On Wi-Fi | See linked declaration and its screen. | No explicit per-entry restriction | [`shortsWifi`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L82) |
| On mobile data | See linked declaration and its screen. | No explicit per-entry restriction | [`shortsMobile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L83) |
| On Wi-Fi | See linked declaration and its screen. | No explicit per-entry restriction | [`thumbnailsWifi`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L85) |
| On mobile data | See linked declaration and its screen. | No explicit per-entry restriction | [`thumbnailsMobile`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L93) |
| Music Audio Quality | See linked declaration and its screen. | No explicit per-entry restriction | [`music`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/QualityIndex.kt#L101) |

## Scrobbling

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Use your own API key | See linked declaration and its screen. | No explicit per-entry restriction | [`ownKey`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L46) |
| API key and secret | See linked declaration and its screen. | No explicit per-entry restriction | [`ownKeyValues`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L47) |
| Show now playing | See linked declaration and its screen. | No explicit per-entry restriction | [`nowPlaying`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L48) |
| Love liked songs | See linked declaration and its screen. | No explicit per-entry restriction | [`sendLikes`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L50) |
| Scrobble files on this device | See linked declaration and its screen. | No explicit per-entry restriction | [`local`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L51) |
| Send waiting listens | See linked declaration and its screen. | No explicit per-entry restriction | [`sendNow`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L52) |
| Use open music data | See linked declaration and its screen. | No explicit per-entry restriction | [`openData`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L53) |
| Add webhook | See linked declaration and its screen. | No explicit per-entry restriction | [`addWebhook`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/ScrobblingIndex.kt#L55) |

## Security

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| App lock | See linked declaration and its screen. | No explicit per-entry restriction | [`appLock`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/SecurityIndex.kt#L25) |
| Lock after | See linked declaration and its screen. | No explicit per-entry restriction | [`lockAfter`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/SecurityIndex.kt#L26) |
| Hide in recent apps | See linked declaration and its screen. | No explicit per-entry restriction | [`hideInRecents`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/SecurityIndex.kt#L27) |

## Taste

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Taste shape | See linked declaration and its screen. | No explicit per-entry restriction | [`shape`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L16) |
| Interests | See linked declaration and its screen. | No explicit per-entry restriction | [`interests`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L17) |
| Channels it favours | See linked declaration and its screen. | No explicit per-entry restriction | [`channels`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L18) |
| Music taste | See linked declaration and its screen. | No explicit per-entry restriction | [`music`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L19) |
| Discovery appetite | See linked declaration and its screen. | No explicit per-entry restriction | [`appetite`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L20) |
| Hidden from you | See linked declaration and its screen. | No explicit per-entry restriction | [`hidden`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L21) |
| Channels you keep watching | See linked declaration and its screen. | No explicit per-entry restriction | [`remembered`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L22) |
| Clear channel memory | See linked declaration and its screen. | No explicit per-entry restriction | [`clearRemembered`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L23) |
| Flow Recap | What you watched and listened to, month by month | No explicit per-entry restriction | [`recap`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L24) |
| Interactions | See linked declaration and its screen. | No explicit per-entry restriction | [`engineInteractions`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L32) |
| Topics | See linked declaration and its screen. | No explicit per-entry restriction | [`engineTopics`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L33) |
| Channels | See linked declaration and its screen. | No explicit per-entry restriction | [`engineChannels`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L34) |
| History | See linked declaration and its screen. | No explicit per-entry restriction | [`engineHistory`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L35) |
| Feed Memory | See linked declaration and its screen. | No explicit per-entry restriction | [`engineFeedMemory`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L36) |
| Suppressed | See linked declaration and its screen. | No explicit per-entry restriction | [`engineSuppressed`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L37) |
| Shorts Seen | See linked declaration and its screen. | No explicit per-entry restriction | [`engineShortsSeen`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L38) |
| Query Memory | See linked declaration and its screen. | No explicit per-entry restriction | [`engineQueries`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L39) |
| Starter searches | See linked declaration and its screen. | No explicit per-entry restriction | [`engineStarters`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L40) |
| Export video profile | See linked declaration and its screen. | No explicit per-entry restriction | [`exportVideo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L41) |
| Import video profile | See linked declaration and its screen. | No explicit per-entry restriction | [`importVideo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L42) |
| Reset video profile | See linked declaration and its screen. | No explicit per-entry restriction | [`resetVideo`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L43) |
| Export music profile | See linked declaration and its screen. | No explicit per-entry restriction | [`exportMusic`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L44) |
| Import music profile | See linked declaration and its screen. | No explicit per-entry restriction | [`importMusic`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L45) |
| Reset music profile | See linked declaration and its screen. | No explicit per-entry restriction | [`resetMusic`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TasteIndex.kt#L46) |

## Topics

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Add Custom Interest | Custom interest (e.g. Jazz, Astrophysics) | No explicit per-entry restriction | [`addInterest`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TopicsIndex.kt#L11) |
| Block a Topic | Videos about these topics won't be recommended. You can also tap Not interested on any video. | No explicit per-entry restriction | [`block`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TopicsIndex.kt#L20) |
| Quick Add | See linked declaration and its screen. | No explicit per-entry restriction | [`quickAdd`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/TopicsIndex.kt#L29) |

## Wellbeing

| Option | Purpose / source summary | Build/API condition | Declaration |
|---|---|---|---|
| Bedtime Reminder | See linked declaration and its screen. | No explicit per-entry restriction | [`bedtime`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L25) |
| Bedtime Start | See linked declaration and its screen. | No explicit per-entry restriction | [`bedtimeStart`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L26) |
| Wake Up Time | See linked declaration and its screen. | No explicit per-entry restriction | [`bedtimeEnd`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L27) |
| Break Reminder | See linked declaration and its screen. | No explicit per-entry restriction | [`breaks`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L28) |
| Reminder frequency | See linked declaration and its screen. | No explicit per-entry restriction | [`breakFrequency`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L29) |
| Daily limit | See linked declaration and its screen. | No explicit per-entry restriction | [`dailyLimit`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L32) |
| Limit | See linked declaration and its screen. | No explicit per-entry restriction | [`dailyLimitTime`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L33) |
| Count music too | See linked declaration and its screen. | No explicit per-entry restriction | [`dailyLimitMusic`](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings/index/WellbeingIndex.kt#L40) |

## Generated options not represented by a single static settings row

### Music home section visibility

[Source](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/components/music/section/MusicHomeShelf.kt)

- Your playlists
- Liked music
- Your subscriptions
- Listen again
- On Repeat
- Time of day mix
- Speed dial
- Rediscover
- Deep cuts
- Artists for you
- Your Daily Discover
- Quick picks
- From the community
- Recommended
- Daily mixes and similar artists
- Live performances
- Music videos for you
- Music videos
- Genre mixes
- More from YouTube Music
- Top Albums
- From artists you love
- New releases
- Charts
- Popular artists
- Mixed for you
- Mood and Genres
- Similar to what you play

### Library section visibility

[Source](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/components/library/LibrarySection.kt)

- History
- Playlists
- Video playlists
- Music playlists
- Watch Later
- Liked videos
- Liked music
- Downloads
- Saved Shorts
- Local media
- Notes
- Settings

### Home-screen widgets

[Source](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/widget/core/FlowWidgets.kt)

- Now Playing
- Turntable
- On Repeat
- Playlist
- Your week
- Continue watching
- Downloads
- Quick actions
- Recognize music

### Theme palette catalogue

[Source](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/theme/ThemeCatalog.kt)

- Flow Default
- Material You
- Monochrome
- Catppuccin
- Green Apple
- Lavender
- Nord
- Tako
- Yin & Yang
- Strawberry Daiquiri
- Kanagawa
- Tokyo Night
- Rosé Pine
- Everforest
- Gruvbox
- Dracula
- Solarized
- Tide
- Sage
- Caffeine
- Claude
- Deep Ocean
- Gunmetal
- Cosmic Void
- Cyberpunk
- Royal Gold
- Cream Paper

### Backup exports and imports

[Source](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/data/backup/BackupKinds.kt)

- Master Backup
- App Data Backup
- Export Engine Profile
- Export Music Engine Data
- Export subscriptions (NewPipe format)
- Watch history
- Playlists
- Import Flow Backup
- Import Master Backup
- Import Flow Engine Data
- Import Music Engine Data
- Import from Google Takeout
- Import from YouTube
- Import Watch History
- Import Likes
- Import YouTube Playlist
- Import Watch Later
- Import YouTube Music Playlist
- Import from NewPipe
- Import NewPipe History
- Import NewPipe Playlists
- Import from LibreTube
- Import LibreTube Playlists
- Import FreeTube History
- Import from Metrolist
- Import Spotify playlists

### Equalizer beyond its one searchable setting

The screen additionally exposes presets, file import, paste-text import, export/share, reset, graphic/parametric editing, response graph and comparison. The settings index alone would miss these. See [EqualizerScreen.kt](https://github.com/Flow-Tube/Flow/blob/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/equalizer/EqualizerScreen.kt) and its component/view-model files.

### Local profiles and sync

Profile editor options include name, color, picture, starting fresh or copying from the running profile, and separate copying of settings, subscriptions and recommendation data. The profile list supports local profile management/switching; “Ask who’s watching” is TV-only. This is distinct from Google-account login.

Device Sync is a separate destination: send/receive, select all/none and selected collections (playlists, watch history, likes, subscribed channels, subscription groups, notes, settings, video recommendation profile and music profile), QR scan/display or manual connection data, verification, consent/merge, progress, completion counts and retry/cancel. These controls are not ordinary scalar settings.

### Recognition and result history

Microphone recognition, recognition from a selected file, cancel/retry, result resolution and recognition-history search/like/delete/clear controls. These are separate from general Settings. The report recommends keeping zTube’s existing fingerprint engine.

### Notes, transcript and playlist actions

Notes: video/channel text, timestamp insertion and clickable times for video notes, library filtering/sorting/reorder and delete/undo. Transcript: language choice, timestamped cues/follow behavior, seek and export menu. Playlist detail includes selection actions such as Download and Remove. These are contextual actions rather than entries in the searchable settings index.

## Screen-directory coverage

All top-level main screen directories at the reviewed commit are listed here. This establishes section coverage, not a claim that every internal function was executed.

- **categories** — 4 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/categories).
- **channel** — 11 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/channel).
- **crash** — 2 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/crash).
- **equalizer** — 6 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/equalizer).
- **history** — 2 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/history).
- **home** — 58 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/home).
- **library** — 25 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/library).
- **lockscreen** — 3 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/lockscreen).
- **music** — 63 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/music).
- **notes** — 7 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/notes).
- **notifications** — 6 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/notifications).
- **onboarding** — 14 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/onboarding).
- **player** — 106 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/player).
- **playlists** — 24 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/playlists).
- **playon** — 8 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/playon).
- **post** — 2 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/post).
- **recap** — 14 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/recap).
- **recognition** — 5 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/recognition).
- **search** — 5 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/search).
- **settings** — 193 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/settings).
- **shorts** — 10 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/shorts).
- **subscriptions** — 31 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/subscriptions).
- **sync** — 26 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/sync).
- **update** — 6 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/update).
- **widgets** — 4 Kotlin screen/support files; [browse source](https://github.com/Flow-Tube/Flow/tree/e8f159aa2f604e8c49da8bae612a48f1655593a5/app/src/main/java/io/github/aedev/flow/ui/screens/widgets).

Catalogue extraction: **478 named static setting declarations**. Includes conditional/status/editor declarations, not a promise of that many visible toggles. Generated backup, shelves, widgets and palette lists above are additional.
