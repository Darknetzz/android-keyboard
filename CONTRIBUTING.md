# Contributing

Roste Keyboard is a small fork of [HeliBoard](https://github.com/HeliBorg/HeliBoard), maintained in spare time, so replies can take a while.

## Where to send it

* **Bugs and ideas:** [GitHub Issues](https://github.com/Darknetzz/android-keyboard/issues). See [Reporting Issues](README.md#reporting-issues).
* **Changes that would suit HeliBoard too:** please send them [upstream](https://github.com/HeliBorg/HeliBoard/blob/main/CONTRIBUTING.md). They reach this fork when it merges a new HeliBoard version.
* **Translations:** [HeliBoard's Weblate](https://translate.codeberg.org/projects/heliboard/). Only add strings here if they are new in this fork.
* **Dictionaries:** the [dictionaries repository](https://codeberg.org/Helium314/aosp-dictionaries).

## Pull requests

1. **Open an issue first**, so we can agree on the change before you spend time on it.
2. Open the pull request on [GitHub](https://github.com/Darknetzz/android-keyboard) against `main`.
3. If it's accepted, it is **applied through GitLab**, not with GitHub's merge button. GitHub is a push mirror, and a merge made there would be overwritten. The change then shows up on GitHub with the next sync.

A pull request should:

* be about one thing, and say what it changes and why
* keep the diff small, which also makes merging new HeliBoard versions easier
* make changes that not everyone will want optional
* link the source of any code that isn't yours, which must be compatible with the [GPL-3.0](LICENSE)
* contain only code you understand and can explain, and say if you used AI (see [AI_USAGE.md](AI_USAGE.md))

Changes that won't be accepted:

* internet permission, analytics, telemetry or crash reporting (see [PRIVACY.md](PRIVACY.md))
* proprietary code or binary blobs

## Building

You need JDK 21 (Android Studio includes one) and the Android SDK. Open the project in [Android Studio](https://developer.android.com/studio), or run:

```sh
./gradlew assembleDebugNoMinify
sh tools/privacy-check.sh
```

The debug app installs next to the release version. Release builds are unsigned unless you add your own `keystore.properties`.

## Finding your way around the code

Much of the code comes from the AOSP keyboard and is old, so be careful with core classes such as `InputLogic`, `Suggest` and `RichInputConnection`. Some starting points:

* **Layouts:** the `layouts` folder in assets, read by `KeyboardParser` and `TextKeyData`. See [layouts.md](layouts.md#adding-new-layouts--languages).
* **Popup keys:** in the layouts, or in `locale_key_texts` for letters specific to a language
* **Touch and swipe:** `PointerTracker`
* **Key and text input:** `PointerTracker` -> `KeyboardActionListenerImpl` -> `LatinIME` -> `InputLogic`
* **Suggestions:** `DictionaryFacilitatorImpl`, `Suggest`, `InputLogic`, `SuggestionStripView`
* **Reading from and writing to the text field:** `RichInputConnection`
* **Settings:** `SettingsValues` and `Settings`, with default values in `Defaults`
* **Emoji:** [make-emoji-keys](tools/make-emoji-keys/README.md)
