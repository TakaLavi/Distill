# Commit messages learned from Vue

What a small local model wrote for 43 commits it had never seen, before and after
training on [Vue's](https://github.com/vuejs/core) history.

## Setup

Install distill from a clone of this repo first, with the first three lines of
[Train on your git history](../README.md#train-on-your-git-history). Then, in that
clone:

```bash
export DISTILL_HOME=~/.distill-vue   # keeps this apart from your captures
distill init --yes
git clone https://github.com/vuejs/core vue
git -C vue checkout cb2be66e
python examples/commit_history.py vue
distill train commit-message
distill eval commit-message
```

- **Model:** Qwen3 4B (`mlx-community/Qwen3-4B-Instruct-2507-4bit`) with distill's
  default settings.
- **Data:** the script saved 240 commits. distill trained on 178, used 19 to follow
  its progress, and kept 43 for the test. The script trims diffs a little differently
  now, so a new run keeps other commits for the test (37) and won't give these exact
  scores.
- **Machine:** MacBook Air, M5, 24 GB. Training and testing took 20 minutes and used
  up to 4.4 GB of memory.

## Scores

| | Untrained | Untrained, told the format | Trained |
| --- | --- | --- | --- |
| Starts with a type, like Vue's own (`chore:`, `fix(ssr):`) | 1 of 43 | 43 of 43 | 43 of 43 |
| One line of at most 72 characters | 4 of 43 | 43 of 43 | 43 of 43 |
| Match with the real message | 51% | 49% | 55% |

"Match" is how close two messages are in meaning, by embedding similarity. For scale,
the message of some other commit in this list scores 23%.

"Told the format" is the same untrained model with this line in front of the request:

> Reply with only a commit message: one line, at most 72 characters, in the form
> type(scope): subject.

So a prompt gets you the format too. Adding five of Vue's own messages to it moved the
match from 49% to 50%.

Don't read much into the match scores. The trained model is 4 points ahead of the
untrained one, but with only 43 commits the real difference could be anywhere from
3 points worse to 11 points better. Without the `fix(ssr):` part at the front it
scores 47%, and the untrained one 50%.

distill still marked the task ready. It asks for a 50% match, a higher match than the
untrained model and 98% valid answers. `distill eval` also shows the range above, but
it doesn't count towards that.

A first try also included subjects of up to 72 characters. That one didn't pass: 6 of
its 37 answers ran over 72, so only 84% had a valid format. The script now skips
subjects over 50.

## All 43 answers

Untrained answers are cut at about 100 characters.

| Real message | Untrained | Trained |
| --- | --- | --- |
| chore(ci): rescan pull requests labeled agentscan | Update AgentScan workflow to trigger on both PR opens and PRs with the "agentscan" label. | ci: fix canary action |
| chore: remove and ignore generated git hooks | Remove obsolete Vite hooks and add `.vite-hooks/` to `.gitignore` This commit removes the outdated … | chore: remove obsolete vite-hooks |
| fix(server-renderer): reject CR in attribute names | Fix: Add support for detecting carriage return (`\r`) in attribute names to prevent SSR injection … | fix(ssr): avoid rendering attributes with carriage return |
| test: add expect warn | Add warning for unhandled errors during SSR render execution | test: avoid unhandled errors in SSR render |
| fix(ssr): resolve nested async teleport content | \*\*Commit Message:\*\* feat(ssr): support SSR teleport with async/await content inside suspense Add … | fix(ssr): support teleport of async nested content |
| chore: ignore entities updates in renovate | Add `entities` to Renovate config to ensure ESM-only package is used, preventing CJS path issues in … | chore: add `entities` to `renovate` |
| chore(sfc-playground): fix header z-index issue | Remove `z-index: 999` from Header and add `z-index: 1` to VersionSelect for consistent z-index … | chore(playground): remove z-index from header |
| chore: fix typo | Fix typo in TypeScript references: update "typescript" to "TypeScript" for consistency and … | chore: fix typo |
| chore: format | Update data() and render() syntax to use JavaScript function syntax (no parentheses) for … | chore(docs): fix typo |
| chore(types): compatible with TS 5.8 | \*\*Commit Message:\*\* feat(scheduler): enhance type safety for nextTick with full type support and … | fix(types): add proper type declarations for nextTick |
| fix(devtools): clear performance measures | `profiling: simplify measure cleanup and improve measure name formatting` | perf: fix measure name |
| fix(ssr): properly init slots during ssr rendering | \*\*Commit Message:\*\* Fix SSR slot handling for async components with v-if by using SSR optimization … | fix(ssr): handle async component slots with `v-if` |
| fix(readme): update contributors image | Update contributors graph to show only first 500 contributors due to image size limitations and add … | chore: fix contributors list image size |
| fix(ci): use `with` instead of `assert` syntax | Fix JSON import to use `with` instead of `assert` for better compatibility with module resolution. | chore: fix size report |
| chore(deps): fix MappingItem type | Fix nullish mapping values in SourceMap processing by adding nullish coalescing for `originalLine` … | fix(compile-template): fix nullish originalColumn |
| chore(compiler-sfc): remove unused variable | Remove ref binding metadata handling from script compilation. | ci: remove dead code |
| fix(types): defineEmits w/ interface declaration | Add support for interface-based emit type declarations in `defineEmits` and simplify the emits type … | feat(types): support interface declarations for defineEmits |
| test(shared): improve test coverage | \*\*feat(shared): add comprehensive tests for normalizeClass, normalizeStyle, and stringifyStyle\*\* … | fix(shared): improve normalizeProp test coverage |
| fix(reactivity): fix nested batch edge case | \*\*Fix: Handle nested batch execution edge case in watch effect batching\*\* This commit addresses a … | fix(reactivity): handle nested batch edge case |
| refactor(reactivity): simplify isDirty condition | Fix redundant version check and improve computed dependency refresh logic in effect. Now properly … | fix(reactivity): fix redundant version comparison |
| ci: prevents action from running on forks | Add continuous release and size reporting workflows for Vue.js Core repository. | ci: add size report action |
| chore(scripts): fix clean script on windows | Update `clean` script to use `--glob` flag for better glob pattern matching and improved … | chore: fix clean command |
| workflow: adjust upload depth | Update job name and path pattern from `pubilsh` to `build-and-upload` for clarity and consistency, … | ci: fix typo |
| workflow: upload-built-packages | \*\*commit message:\*\* ci: rename and refactor publish workflow to upload built packages as artifacts … | ci: simplify release action |
| test: rectify accidentally passing test | Fix: Correctly validate `srcObject` prop null handling in patchProp — ensure null values reset to … | fix(jsx): handle `srcObject` prop |
| feat(custom-element): useHost() helper | \*\*Commit Message:\*\* feat(runtime-dom): add `useHost` and enhance `useShadowRoot` for custom … | feat: export `useHost` |
| chore: fix wrong test name for useShadowRoot | Refactor: Renamed `useCustomElementRoot` to `useShadowRoot` for accuracy and consistency with DOM … | feat: rename test |
| chore: fix useShadowRoot warning method name | Fix: Corrected warning message in `useShadowRoot` to reflect actual API name and update reference … | feat: fix typo |
| types: custom element interface should be internal | \*\*Refactor: Move child style injection/removal to internal `_` methods for better encapsulation and … | fix(hmr): hide child style methods |
| workflow: fix release workflow [ci skip] | Create GH Release and Release workflows: renamed and updated for clarity and consistency - Renamed … | ci: gh release |
| feat(custom-element): useShadowRoot() helper | \*\*Commit Message:\*\* feat(dom): add `useShadowRoot` hook and enhance custom element support … | feat: support useShadowRoot() |
| release: v3.4.33 | \*\*feat(release): v3.4.33 release with bug fix for v-html undefined handling\*\* This release updates … | release: v3.4.33 |
| chore(build): fix build error on Windows | `fix: use _process instead of process in exec function to avoid shadowing` | fix(windows): avoid spawning shell on win32 |
| chore: move useTemplateRef tests | Rename `apiTemplateRef.spec.ts` to `useTemplateRef.spec.ts` to align with the helper function name … | chore: rename test file |
| refactor: move useTemplateRef file | refactor: move `useTemplateRef` from `apiTemplateRef` to `helpers/useTemplateRef` for better … | feat: export `useTemplateRef` |
| test: test case for #11286 | Add test for error handling in computed properties (#11286) | test: handle error in computed |
| fix(runtime-core): avoid recursive warning | \*\*feat(warning): add warning suppression to prevent infinite recursion\*\* | perf(perf): avoid warning recursion |
| test(runtime-core): test effectscope instance null | \*\*feat(apiWatch): add test for catching immediate watch effect errors in effect scope using … | test: add test case for watch immediate error in effect scope |
| test: edge case for decodeHtmlBrowser | Add tests for handling of literal double and single quotes in HTML decoding. | test: add more html decode test |
| chore: remove codspeed plugin | \*\*Remove `@codspeed/vitest-plugin` and related dependencies\*\* This commit removes the … | chore: remove @codspeed/vitest-plugin |
| chore(repl): avoid duplicate formatter mounts | \*\*feat(devtools): add Vue-specific custom formatter support with conditional initialization\*\* This … | fix(customFormatter): avoid duplicate `initCustomFormatter` in devtools |
| fix(shared): unwrap refs in toDisplayString | \*\*feat(shared): add support for ref and Symbol values in toDisplayString\*\* This commit enhances the … | fix(shared): support display of refs |
| chore: format | Fix typo in vModelText directive: corrected comma placement in beforeUpdate handler to properly … | fix(v-model): fix typo |
