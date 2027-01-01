# Changelog

## [0.4.1](https://github.com/unified-systems-com/git-serious-tap/compare/v0.4.0...v0.4.1) (2027-01-01)


### Bug Fixes

* pin administrivia v0.5.1 ([7cc97e5](https://github.com/unified-systems-com/git-serious-tap/commit/7cc97e5c791e41d22913363fd68c99f9ff9ae6ae))
* pin administrivia v0.5.1 ([a9fbffd](https://github.com/unified-systems-com/git-serious-tap/commit/a9fbffd5e4b62dccfeefe54ace28589164d60e59))

## [0.4.0](https://github.com/unified-systems-com/git-serious-tap/compare/v0.3.1...v0.4.0) (2027-01-01)


### ⚠ BREAKING CHANGES

* requires tap 0.10 on a fresh grid; tap 0.9 and earlier are no longer supported.

### Bug Fixes

* run on tap 0.10 ([48e9eaa](https://github.com/unified-systems-com/git-serious-tap/commit/48e9eaa9c10ac9fb1a0031d984dcbfc9570344cf))

## [0.3.1](https://github.com/unified-systems-com/git-serious-tap/compare/v0.3.0...v0.3.1) (2026-12-08)


### Bug Fixes

* raise the tap floor to v0.7.1 (tap[#1760](https://github.com/unified-systems-com/git-serious-tap/issues/1760)) ([e0d6f4b](https://github.com/unified-systems-com/git-serious-tap/commit/e0d6f4bcfaf0ed1c0ef2216cda5b87f9efa83400))
* raise the tap floor to v0.7.1 (tap[#1760](https://github.com/unified-systems-com/git-serious-tap/issues/1760)) ([b944dae](https://github.com/unified-systems-com/git-serious-tap/commit/b944daec2bafbea7b554cf0dca277cdbfaf488d7))

## [0.3.0](https://github.com/unified-systems-com/git-serious-tap/compare/v0.2.0...v0.3.0) (2026-12-03)


### ⚠ BREAKING CHANGES

* **boot:** needs github_core v0.15.3 on tap 0.6.4. Operators must remove `owner`, `repos` and `initial_run_limit` from the github_core:collector envelope (github_core refuses an envelope that still carries them). A grid that ran github_core 0.15.2 or earlier must be reloaded on a fresh volume: boot cannot delete the old not_configurable configuration yet (tap#1502).

### Features

* **boot:** run github_core v0.15.3's configurable collector through a declared configuration ([8002d0a](https://github.com/unified-systems-com/git-serious-tap/commit/8002d0a40cec145ce52446c67d7a8a0a78a81e2f))

## [0.2.0](https://github.com/unified-systems-com/git-serious-tap/compare/v0.1.4...v0.2.0) (2026-12-03)


### ⚠ BREAKING CHANGES

* **tap:** requires tap 0.6.4 and github_core 0.15.2. The schedule now targets github_core's run configuration, and every profile that seeds git_serious must seed github_core's run_configuration bundle.

### Features

* **tap:** cut over to tap v0.6.4 ([362e452](https://github.com/unified-systems-com/git-serious-tap/commit/362e45206394d3b19581aa6d5d3afc6f920e76f0))


### Bug Fixes

* **queries:** generate the query-pack bundle at the 0.6 header floors ([91f3a5e](https://github.com/unified-systems-com/git-serious-tap/commit/91f3a5e17aae63a6e03e14bc965b1ec6ad161d18))

## [0.1.4](https://github.com/unified-systems-com/git-serious-tap/compare/v0.1.3...v0.1.4) (2026-11-25)


### Miscellaneous Chores

* release 0.1.4 ([904821e](https://github.com/unified-systems-com/git-serious-tap/commit/904821e3b6f26961f7b9bee96c281792c2431748))

## [0.1.3](https://github.com/unified-systems-com/git-serious-tap/compare/v0.1.2...v0.1.3) (2026-11-19)


### Features

* **ci:** add the hourly product-health check [via bom-bom-support] ([86fbc47](https://github.com/unified-systems-com/git-serious-tap/commit/86fbc4771bacd2b2939f08f9a59dcd847fb42b6a))


### Bug Fixes

* **ci-record:** pin the dependency releases that carry their Dimension seeds ([7142474](https://github.com/unified-systems-com/git-serious-tap/commit/71424741110af412da59332c5d8fa53222dcabf9))
* **ci-record:** pin the dependency releases that carry their Dimension seeds ([9099130](https://github.com/unified-systems-com/git-serious-tap/commit/90991302d34b7b0edab3eecbfebe8dd9c3827af5))

## [0.1.2](https://github.com/unified-systems-com/git-serious-tap/compare/v0.1.1...v0.1.2) (2026-11-05)


### Bug Fixes

* **deps:** pin the product record's plugins by commit, and correct the github-core bound comment ([c936237](https://github.com/unified-systems-com/git-serious-tap/commit/c93623700e71878ada51a6457efd4f0cf3eb3343))

## [0.1.1](https://github.com/unified-systems-com/git-serious-tap/compare/v0.1.0...v0.1.1) (2026-10-25)


### Features

* consume git_core — a second seed search walks the neutral repository to refs (landing v0.7.1); the gate names git_core__git_ref (v0.1.2); git_core installs first ([055dcd8](https://github.com/unified-systems-com/git-serious-tap/commit/055dcd8a135f67f5348b8147a00ee7418c26e6d7))
* consume git_core — the machinery scene reaches refs through the neutral repository (landing v0.7.0), the gate's cache anti-join names git_core__git_ref (v0.1.2); git_core installs first in the record and CI profile ([2ae2f36](https://github.com/unified-systems-com/git-serious-tap/commit/2ae2f36d02d523f8605e54f14b8452f6f75b4a30))
* **design:** the query pack as a working board, the query page as a profile, icons on every typed object ([57175f7](https://github.com/unified-systems-com/git-serious-tap/commit/57175f718e8688dc7c9130730740dfd36c2b9de7))
* follow github_core's edge rename wave — STORES_CACHE / SCOPED_TO_REF in the gate's cache anti-join (v0.1.3), renamed slugs in the landing descriptions (v0.7.2) and projection comments (github-core[#79](https://github.com/unified-systems-com/git-serious-tap/issues/79)) ([b5c4272](https://github.com/unified-systems-com/git-serious-tap/commit/b5c4272139a0a3e082c781a31511f3378cda4cb9))
* **gates:** the gates table beneath the status wall and atop the gate page (landing v0.5.3, gate v0.1.1) ([3528122](https://github.com/unified-systems-com/git-serious-tap/commit/35281221a9e7be8dba4271dbf7922abddc7b9679))
* **gate:** the gate view — what must be true for a commit to land, and what we cannot see ([#31](https://github.com/unified-systems-com/git-serious-tap/issues/31)) ([1a667db](https://github.com/unified-systems-com/git-serious-tap/commit/1a667db3b22ccfd5c8cd6179527983243b9c553a))
* **landing:** Elapsed / vs usual / n as sortable columns; History as a per-workflow sparkline (v0.5.1) ([7c78255](https://github.com/unified-systems-com/git-serious-tap/commit/7c78255f129c9c28d9f93f463f66c1119fb4ae26))
* **landing:** Elapsed / vs usual / n as sortable columns; History as a per-workflow sparkline (v0.5.1) ([c6dcaaf](https://github.com/unified-systems-com/git-serious-tap/commit/c6dcaafc00c7ae6e379813f14ed3787634036c05))
* **landing:** graph row at 9fr of 12; org view on the shared chrome (v0.4.1) ([e23c928](https://github.com/unified-systems-com/git-serious-tap/commit/e23c928a397a5efac20ebcda32dcc300fd903578))
* **landing:** Run after the glyph, short repository names, heading pop-overs, 60 s auto-refresh (v0.5.2) ([150f79e](https://github.com/unified-systems-com/git-serious-tap/commit/150f79e8ecbbe560ca2cb8b75405e53f28be4e9b))
* **landing:** Run after the glyph, short repository names, heading pop-overs, 60 s auto-refresh (v0.5.2) ([f773b75](https://github.com/unified-systems-com/git-serious-tap/commit/f773b75de5f1aadef2337dd5a31c96d4c73a9723))
* **landing:** the account's CI/CD system as one legible picture, with the status wall on it ([3d2eef3](https://github.com/unified-systems-com/git-serious-tap/commit/3d2eef323dac29119822f0ff9eeb5b655c3fc6a0))
* **landing:** the landing IS the machinery view of the primary repository (v0.4.0, [#35](https://github.com/unified-systems-com/git-serious-tap/issues/35)) ([3cf9731](https://github.com/unified-systems-com/git-serious-tap/commit/3cf97318028c48d1646eceab65cf4c5b68fb28c8))
* **landing:** the landing is the machinery view of the primary repository (v0.5.3) ([02c412e](https://github.com/unified-systems-com/git-serious-tap/commit/02c412ed0c192c236abcb291bdd0f1fa1c92a65c))
* **landing:** the status wall as tables beneath the graph (v0.3.0) ([0555cf4](https://github.com/unified-systems-com/git-serious-tap/commit/0555cf47a5b73283595edd031e1e7ad72c319988))
* **landing:** the status wall's v0.5 columns and scrolling heights on the machinery landing (v0.5.0) ([eb5a8c2](https://github.com/unified-systems-com/git-serious-tap/commit/eb5a8c24ebb90d8211685ef653a2ff8d3428d355))
* **landing:** the status wall's v0.5 columns and scrolling heights on the machinery landing (v0.5.0) ([120e08d](https://github.com/unified-systems-com/git-serious-tap/commit/120e08dde9a64ed78d9a3d2904317a41c9100b8f))
* **machinery:** a workflow box opens that workflow's page, and so does a job box inside it ([147e809](https://github.com/unified-systems-com/git-serious-tap/commit/147e80935b252e184be953d4580ad78ea7735d49))
* **machinery:** a workflow or job box opens that workflow's page ([77bf853](https://github.com/unified-systems-com/git-serious-tap/commit/77bf8534163eef9be86529a05d756362d12a2bd6))
* **org:** nest everything under github.com, bigger labels, drop the OIDC issuer ([3f4dba8](https://github.com/unified-systems-com/git-serious-tap/commit/3f4dba858f7ca71829a9af8172ac8d8206334528))
* **org:** split the organization view out of the landing as its own page ([aac8264](https://github.com/unified-systems-com/git-serious-tap/commit/aac82643ea7fc97022fd9465b0c60a31e65b3b4e))
* product skeleton — manifest, boot record, landing graph, and the CI that gates them ([#23](https://github.com/unified-systems-com/git-serious-tap/issues/23)) ([4bd5fa0](https://github.com/unified-systems-com/git-serious-tap/commit/4bd5fa00f2e75ab6738a10fc5c123eb77cf35881))
* **queries:** the BloodHound query pack — 79 queries translated to Gryphon, a page each, live answers for the 35 that run ([#80](https://github.com/unified-systems-com/git-serious-tap/issues/80)) ([b972cc4](https://github.com/unified-systems-com/git-serious-tap/commit/b972cc4181a58850cc787df572db8b4a89bb7034))
* **queries:** the BloodHound query pack — 79 SpecterOps queries translated to Gryphon, a page each, and the live answer for the ones that run ([6fba8d9](https://github.com/unified-systems-com/git-serious-tap/commit/6fba8d90be293051ddab8cdd2654c0666c2541f5))
* **record:** the landing page is decided in the boot record — web.landing_entity_id + web.landing_slug; landing bundle v0.6.0 drops the retired landing_page node ([47060f3](https://github.com/unified-systems-com/git-serious-tap/commit/47060f367149efd56fe493b576e2ab19ba2eba4b))
* **record:** the landing page is decided in the boot record — web.landing_entity_id + web.landing_slug; landing bundle v0.6.0 drops the retired landing_page node ([f1c0877](https://github.com/unified-systems-com/git-serious-tap/commit/f1c08774a4fe61dcc8917eb0cd39fe52e95e2b72))
* **repository-page:** one page per repository — identity, machinery, open pull requests with the check verdict, the status wall filtered to this repository (/git-serious/repository?repo=owner/name) ([9581d5c](https://github.com/unified-systems-com/git-serious-tap/commit/9581d5cc8d7306af106333830089515abbadaab0))
* **repository-page:** one page per repository — machinery on top, open pull requests with the check verdict, the status wall filtered to this repository (/git-serious/repository?repo=owner/name) ([8e39063](https://github.com/unified-systems-com/git-serious-tap/commit/8e390633f5db3ccd2f17a646813a3285cc30cf5a))
* **repository-page:** one status wall for every page (optional ?repo=), identity table as groups, badges and no chrome ([c0f6a9e](https://github.com/unified-systems-com/git-serious-tap/commit/c0f6a9e483ab0dbb153e24774631ea8e914fe2f2))
* **repository-page:** one status wall for every page, and the identity table as groups, badges and no chrome ([0f2b412](https://github.com/unified-systems-com/git-serious-tap/commit/0f2b412d5434292c69209ea5c5139550b3a72939))
* **repository-page:** the identity table is one row of headings over one row of values — no group row, each value centred under its heading with its first letter upper-cased (identifiers as written) ([2412069](https://github.com/unified-systems-com/git-serious-tap/commit/24120694e786aabe7d1a1b98973ac6d662438efa))
* **repository-page:** title-case panel names, no sort on the one-row identity table, PR title links to GitHub ([21cd46f](https://github.com/unified-systems-com/git-serious-tap/commit/21cd46f08bb07cf88128b408024b21c2be6b195e))
* **repository-page:** title-case panel names, no sort on the one-row identity table, PR title opens the pull request ([1275a69](https://github.com/unified-systems-com/git-serious-tap/commit/1275a694e64f0ad9d262f9f11270425509664379))
* retire /git-serious/workflow; every workflow link opens github_core's page by workflow_id ([4a3ac2b](https://github.com/unified-systems-com/git-serious-tap/commit/4a3ac2bd2f6b1c9648070dde165df1f9c9d893b1))
* retire /git-serious/workflow; every workflow link opens github_core's page by workflow_id ([0eb69c2](https://github.com/unified-systems-com/git-serious-tap/commit/0eb69c2c3405765e40d3e6ab11c0d430edb27472))
* **scene:** machinery scene searches carry secrets and their edges ([#82](https://github.com/unified-systems-com/git-serious-tap/issues/82)) ([575fcc4](https://github.com/unified-systems-com/git-serious-tap/commit/575fcc468b0cd7fcba064559d297cd9630bd0074))
* **scene:** the machinery scene carries actions_secret nodes and the DEFINES_SECRET / REFERENCES_SECRET edges ([3ff146e](https://github.com/unified-systems-com/git-serious-tap/commit/3ff146efd7efc315b1cccbb160431d6c52773d1e))
* **schedule:** re-fire the github_core collector every ten minutes (github-core[#33](https://github.com/unified-systems-com/git-serious-tap/issues/33)) ([2456a47](https://github.com/unified-systems-com/git-serious-tap/commit/2456a47acdf2e0368ea3c8b098ea8ad440686995))
* **schedule:** re-fire the github_core collector every ten minutes (github-core[#33](https://github.com/unified-systems-com/git-serious-tap/issues/33)) ([1caf5f4](https://github.com/unified-systems-com/git-serious-tap/commit/1caf5f484aa06c7740ff3f5f49676dfdca69b0f0))
* **secrets:** the secrets page and a page per secret — held where, used by whom, and the names nothing defines ([06a3f16](https://github.com/unified-systems-com/git-serious-tap/commit/06a3f1607f926d423579f22e07b1ff3abbfebcac))
* **secrets:** the secrets page and a page per secret — held where, used by whom, and the names nothing defines ([b807981](https://github.com/unified-systems-com/git-serious-tap/commit/b80798139d129593e11776e0142628a07212ddaf))
* **workflow-page:** Elapsed / vs usual / n as sortable columns; in-flight runs show a dash (v0.1.1) ([7228e15](https://github.com/unified-systems-com/git-serious-tap/commit/7228e15b1b3c394886670a98a28f555d1da9dac8))
* **workflow-page:** first light — one workflow, its runs, and a machinery placeholder ([874686d](https://github.com/unified-systems-com/git-serious-tap/commit/874686d055d58be3cda2805adf6e039e7e3657ee))
* **workflow-page:** first light — one workflow, its runs, and a machinery placeholder (spec + GRIFT) ([0a20e44](https://github.com/unified-systems-com/git-serious-tap/commit/0a20e44ca9f9daac80531bb6f40f1073d59b707b))
* **workflow-page:** heading pop-overs, 60 s auto-refresh on the runs, short repository name (v0.1.2) ([dd987ea](https://github.com/unified-systems-com/git-serious-tap/commit/dd987eacc7ff88e8358afdd493f7ee79fabb59bb))


### Bug Fixes

* **boot:** pin the commit beside every git source's rev in the CI record ([50a63f8](https://github.com/unified-systems-com/git-serious-tap/commit/50a63f8eb85776ded5097baf51ac758036b7556a))
* **boot:** pin the commit beside every git source's rev in the CI record [via bom-bom] ([4ff7775](https://github.com/unified-systems-com/git-serious-tap/commit/4ff7775ac225333c15f3f996e70510e33776b6ad))
* **boot:** the self-pin named a branch that merging deleted ([#25](https://github.com/unified-systems-com/git-serious-tap/issues/25)) ([226eae2](https://github.com/unified-systems-com/git-serious-tap/commit/226eae2d4cd63d7d44b9f8f8278f3b1e363ca40d))
* **ci-record:** install zizmor in the CI stack — the optional dependency the strict validator requires the closure to carry ([31be6ef](https://github.com/unified-systems-com/git-serious-tap/commit/31be6efd1d04ebd99075fcc81a33618e3d8a4e04))
* **ci-record:** pin zizmor-tap to release tags, not commit SHAs ([#135](https://github.com/unified-systems-com/git-serious-tap/issues/135)) ([c15bb30](https://github.com/unified-systems-com/git-serious-tap/commit/c15bb30d6eccf07ecfc1f68fc44433adc8471f83))
* **ci-record:** waive zizmor's Rust crypto providers in the CI stack, as zizmor's own record does ([f8388b3](https://github.com/unified-systems-com/git-serious-tap/commit/f8388b3f45282c000c3386a5e4ad97c33146a135))
* **deps:** github_core &gt;=0.7.0,&lt;0.8 — the old range excluded the only version that works ([ad1df27](https://github.com/unified-systems-com/git-serious-tap/commit/ad1df270ac65668a70e2bfa074c89b09d242a763))
* **deps:** widen the github_core ceiling to admit 0.12 ([3b62200](https://github.com/unified-systems-com/git-serious-tap/commit/3b62200d8b4b30a1d2d1e078e10e2a0e7adb9d53))
* **deps:** widen the github_core ceiling to admit 0.12 ([6deb631](https://github.com/unified-systems-com/git-serious-tap/commit/6deb63169261a308f906b6a78902f12cfa65ff58))
* **landing:** v0.5.1 batch id is a fresh uuid7 — the merged commit reused an edge's entity id, which the importer refuses ([852f823](https://github.com/unified-systems-com/git-serious-tap/commit/852f823d6e9ce24a158dceeb112683d7a3f45b50))
* **manifest:** declare zizmor as an optional dependency — the secrets panels import it behind a guard (conformance lane on PR# 79) ([701a265](https://github.com/unified-systems-com/git-serious-tap/commit/701a2654862350d55880c7c1f4affd5c69fdeef2))
* **pack:** generator parses its one flag with argparse and writes only to its module constant; drop a tautological assertion (SonarCloud on PR# 81) ([ea8e10f](https://github.com/unified-systems-com/git-serious-tap/commit/ea8e10fd51eb0738270d71e09d461ea0e35d5f39))
* **pack:** write the bundle through json.dump on an opened handle (SonarCloud S2083 on PR# 81) ([a7f3efc](https://github.com/unified-systems-com/git-serious-tap/commit/a7f3efc05f8273cb6aa099ab0c0fb0459d915094))
* **repository-page:** the identity table's repository column stays left-aligned; the rest centre under their headings ([039140d](https://github.com/unified-systems-com/git-serious-tap/commit/039140db3fe2b804184c92908ccfbf189243b9ae))
* **repository-page:** the page is reached by link, not the top nav (a parameterized page has nothing to show without ?repo); spec statuses flipped to what was observed on three repositories; the two core gaps cited (tap[#354](https://github.com/unified-systems-com/git-serious-tap/issues/354) empty message, tap[#355](https://github.com/unified-systems-com/git-serious-tap/issues/355) same-origin nav rule) ([984e564](https://github.com/unified-systems-com/git-serious-tap/commit/984e564f85aa8903bdfce7f6ca3671eaa8cc1d06))
* **schedule:** the batch id was empty — zsh arrays are 1-indexed, so ${U[0]} was nothing (import refused it) ([d0d1dc3](https://github.com/unified-systems-com/git-serious-tap/commit/d0d1dc3c4c2d9db64fe88b03edd731b874506907))
* **workflow-page:** a freshly minted batch id — v0.1.1 had reused the landing v0.5.0 batch id ([4771323](https://github.com/unified-systems-com/git-serious-tap/commit/47713231c0bd455ffa865e4612e078ea8d1ad0ff))


### Performance Improvements

* **machinery:** one shared edge search for every machinery view, narrowed to the 13 edge types that draw ([c59d17c](https://github.com/unified-systems-com/git-serious-tap/commit/c59d17cb58d9e52719a895a7f4cf45b2b16a7c23))
* **machinery:** one shared edge search, narrowed to the 13 types that draw (23 MB → 1.8 MB) ([7509117](https://github.com/unified-systems-com/git-serious-tap/commit/750911737b15e612d5798cc4731d633ecaa8d661))


### Documentation

* §3.10 observable-conditions checklist becomes three real tables ([#21](https://github.com/unified-systems-com/git-serious-tap/issues/21)) ([8a047e1](https://github.com/unified-systems-com/git-serious-tap/commit/8a047e128acab0b61de185e7d0829def013fdf87))
* land the three orphaned research artifacts (overlay consensus, shape of a pipeline, day-one audit) ([#32](https://github.com/unified-systems-com/git-serious-tap/issues/32)) ([6226bd4](https://github.com/unified-systems-com/git-serious-tap/commit/6226bd403fa51db16354731d37fe1c49761152ed))
* name the problem — README manifesto for git-serious ([4bb3ba4](https://github.com/unified-systems-com/git-serious-tap/commit/4bb3ba411987fc7c679ecf5d25145e30395eb0a6))
* **pack:** the 2FA query's caveat names the method restriction GitHub does not expose ([64e340c](https://github.com/unified-systems-com/git-serious-tap/commit/64e340c148384be8b6c68f689905382faaa1b48a))
* **readme:** the landing page screenshot near the top — this has a UI and it does a thing ([d999067](https://github.com/unified-systems-com/git-serious-tap/commit/d99906768470dd89f9ed60ba9e681c84c9debd8f))
* **readme:** the landing page screenshot near the top ([#38](https://github.com/unified-systems-com/git-serious-tap/issues/38)) ([7ad8f0b](https://github.com/unified-systems-com/git-serious-tap/commit/7ad8f0b9b7b3424829226bd88129f3bbb10ac5df))
* research passes — CI/CD shape review, security prior art, kernel pipeline ([#19](https://github.com/unified-systems-com/git-serious-tap/issues/19)) ([6bd9475](https://github.com/unified-systems-com/git-serious-tap/commit/6bd94755971111e416613ebe89ebe62c4d7855c4))
* vocabulary-research passes — incidents, standards, platform models, field players ([#20](https://github.com/unified-systems-com/git-serious-tap/issues/20)) ([8364491](https://github.com/unified-systems-com/git-serious-tap/commit/8364491b5c29a82c0c482050f957a9630e6ddb0e))
