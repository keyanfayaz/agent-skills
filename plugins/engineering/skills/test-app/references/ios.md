# Native iOS

Identify the Xcode project or workspace, shared scheme, test plan, test targets, and available simulator. Check `Package.swift` for modules that support host tests. Use Swift Testing for new unit or integration tests on a compatible toolchain. Keep XCTest conventions in existing targets, and use XCTest with XCUIAutomation (XCUITest) for app UI.

| Risk | Test design |
| --- | --- |
| Swift logic or state | Use `@Test` and `#expect` in a Swift Testing target, or XCTest assertions in an XCTest target. Inject a clock or client for async state transitions. Await completion. Give parallel cases independent state. |
| Persistence or networking adapter | Exercise the production repository against a temporary store, or exercise real request and decoding code with a fixture transport. For disk persistence, close then reopen the store before reading. |
| SwiftUI or UIKit interaction | Launch `XCUIApplication` with deterministic test data, locate controls by accessibility identifier or label, perform the interaction, and assert the resulting state. Use bounded waits for asynchronously presented elements. |

**Example.** For a draft lost after relaunch, test save-and-reopen against a temporary on-disk store. If the defect occurs only through navigation or app lifecycle, also launch the app, enter a draft, terminate, relaunch using the same test store, and reopen it. Reset state at the start of the test.

**Run.** Use `swift test --filter DraftTests` for a host-compatible Swift package. For app or UI targets, discover the scheme and destinations with `xcodebuild -list` and `xcodebuild -scheme "$SCHEME" -showdestinations`, adding the project's `-workspace` or `-project` selection as needed. With values from that project and an available simulator, a focused workspace run looks like this.

```sh
xcodebuild test -workspace "$WORKSPACE" -scheme "$SCHEME" \
  -destination "platform=iOS Simulator,id=$SIMULATOR_ID" \
  -only-testing:"$TEST_TARGET/$TEST_CLASS" -resultBundlePath "$RESULT_BUNDLE"
```

Choose a fresh `.xcresult` path and attach the relevant failure or screenshot. If the simulator is unavailable, run supported host tests and identify the blocked iOS target.

For a target migrating from XCTest or isolating async tests that run in parallel, see [Antoine van der Lee’s Swift Testing skill](https://github.com/AvdLee/Swift-Testing-Agent-Skill).

[Apple testing in Xcode](https://developer.apple.com/documentation/xcode/testing) · [Swift Testing](https://developer.apple.com/documentation/testing/) · [XCUIAutomation](https://developer.apple.com/documentation/xcuiautomation)
