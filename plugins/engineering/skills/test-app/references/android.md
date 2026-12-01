# Native Android

Read the Gradle wrapper, module build file, test source sets, CI variant and instrumentation runner. Determine whether the changed screen uses Compose, Views, or both.

| Risk | Test design |
| --- | --- |
| Kotlin or Java logic, ViewModel state | Use the configured JUnit runner under `src/test`. For coroutines, use `runTest` and inject test dispatchers sharing its scheduler. Drive a fake repository and assert the observable state. |
| Storage or Android framework integration | Exercise the real adapter under `src/androidTest` when it depends on the platform. For a Room migration or restart bug, open a temporary on-disk database with the relevant prior schema and verify the stored data after upgrade or reopen. |
| App screen or journey | Use Compose UI tests for the semantics tree and Espresso for Views. Launch the activity with a known state on an emulator or device. Perform the user action and assert the resulting text, state, or navigation. |

**Example.** For a failed sync, use a JVM test to exercise failure then retry with controlled repository responses. Add an instrumented test when the suspected break is in the retry button's wiring, the actual database, or activity recreation. Let the UI framework synchronize and use an idling resource or condition for external work.

**Run.** Discover the module and variant with `./gradlew projects` and the module's `tasks --all`. For an `app` module with a debug variant, examples are `./gradlew :app:testDebugUnitTest --tests 'com.example.SyncViewModelTest'` and `./gradlew :app:connectedDebugAndroidTest`. Substitute the actual class and tasks. The connected task needs an emulator or device. Record the API level, variant, and failing test report when relevant.

[Android test strategy](https://developer.android.com/training/testing/fundamentals/strategies) · [Testing coroutines](https://developer.android.com/kotlin/coroutines/test) · [Compose UI tests](https://developer.android.com/develop/ui/compose/testing) · [Gradle test commands](https://developer.android.com/studio/test/command-line)
