# Flutter

Use this guide for Flutter modules that ship to iOS or Android. Inspect `pubspec.yaml`, `test/`, `integration_test/`, flavors, and CI for the project's Flutter SDK and runner.

| Risk | Test design |
| --- | --- |
| Dart logic | Use `test` or the existing `flutter_test` suite for a model, state transition, or serializer. Control external dependencies. |
| Widget interaction | Use `testWidgets` and `WidgetTester`. Pump the widget with its actual providers, enter input, tap the control, pump the expected frame, and assert visible state or semantics. Use bounded pumps around repeating animations. |
| App or plugin integration | Use the SDK's `integration_test` on a supported target for navigation, persistence, or platform-channel behavior. For native permission dialogs, use the project's native-capable harness or record the device step separately. |

**Example.** Test retry/error presentation with a widget and fake service. If the failure involves platform storage, run a device test using the actual plugin and read the saved value back.

**Run.** For existing paths, use `flutter test test/draft_test.dart` and `flutter test integration_test/draft_test.dart -d "$DEVICE_ID"`. Select a device from `flutter devices` and include project-specific flavor flags when required.

[Flutter testing overview](https://docs.flutter.dev/testing/overview) · [Integration tests](https://docs.flutter.dev/testing/integration-tests)
