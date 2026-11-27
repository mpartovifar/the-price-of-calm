## 2.0.0-unreleased (2026-11-27)

### Features

* **analysis:** read report tables back from markdown ([bcff2e0](https://github.com/mpartovifar/the-price-of-calm/commit/bcff2e082a1d0789309741071cb297c9cef2e1e3))
* **app:** add a v2 and out-of-sample tab to the dashboard ([8ba7444](https://github.com/mpartovifar/the-price-of-calm/commit/8ba7444c5c6af360e120f8a9d9883c6c9450a5ce))
* **config:** add the panel study parameters ([b8b1f53](https://github.com/mpartovifar/the-price-of-calm/commit/b8b1f53fae52a644929c01ec56ba43433521eed6))
* **external:** check the BBC window against INE weddings and clothing sales ([0a558d4](https://github.com/mpartovifar/the-price-of-calm/commit/0a558d44577a57642e1d8ea5cf0b85e70aa6cbfd))
* **holdout:** add frozen holdout data and run the pre-registered tests ([9657c7c](https://github.com/mpartovifar/the-price-of-calm/commit/9657c7ccbd953068506c65633415494da5ac70f2))
* **holdout:** add the pre-registered out-of-sample runner ([780e0c9](https://github.com/mpartovifar/the-price-of-calm/commit/780e0c99ee93ff1179b14d29b19e8611f6d8e814))
* **inference:** re-test hypotheses with HAC errors and calendar controls ([96a3600](https://github.com/mpartovifar/the-price-of-calm/commit/96a3600bbdb1447fa2a60f6668dfad8307906ffd))
* **ingestion:** cache the Inditex corporate calendar ([21f4cef](https://github.com/mpartovifar/the-price-of-calm/commit/21f4cefd6ca92175a41a507a090d2aa39157e707))
* **panel:** add an exploratory volatility decomposition and record the results ([b2f0eb6](https://github.com/mpartovifar/the-price-of-calm/commit/b2f0eb6214b89efff31d1084dd2b2cdc6169c736))
* **panel:** add frozen panel data and run the pre-registered tests ([3a77096](https://github.com/mpartovifar/the-price-of-calm/commit/3a77096aa592f138bdb9242caab6d8325bdaa5f3))
* **panel:** add studies A, B and C and the pre-registered decision rules ([df8ace2](https://github.com/mpartovifar/the-price-of-calm/commit/df8ace2554eae2fc965d900fb8e85e16970b9f60))
* **panel:** add the panel data layer and factor loaders ([58dbb9c](https://github.com/mpartovifar/the-price-of-calm/commit/58dbb9c2238cb90fb1897a6c612e4111aa7fe448))
* **peers:** add H&M as a same-model control for the BBC window ([e0d9675](https://github.com/mpartovifar/the-price-of-calm/commit/e0d96756b03dc3499ca781af7ba841896e49388b))
* **sourcing:** add the sourcing-evidence log validator and an empty template ([c2ce617](https://github.com/mpartovifar/the-price-of-calm/commit/c2ce61712d7237d841f08e45ec732d22d3fc4714))
* test BBC window against placebo windows and by season ([b07d6f5](https://github.com/mpartovifar/the-price-of-calm/commit/b07d6f5aaefcee66f2e9b08f25ee897a535add19))

### Bug Fixes

* **app:** show H3 as not established and add the v2 caveat ([a61b5bc](https://github.com/mpartovifar/the-price-of-calm/commit/a61b5bc3df1900b69a80ccba8a944b8173be862e))

### Refactoring

* let calendar download and volume models take any ticker ([575c94b](https://github.com/mpartovifar/the-price-of-calm/commit/575c94bb55f5c47930659ea632f91c36f3196174))

### Tests

* cover the dashboard's v2 tab and the corrected H3 card ([f83ccc5](https://github.com/mpartovifar/the-price-of-calm/commit/f83ccc5461434514b5ce1d56442c120897502a8c))
* cover the sourcing log validator ([f73b55a](https://github.com/mpartovifar/the-price-of-calm/commit/f73b55a348f0e88772b6f1217cfe35486bd8f883))
* guard the manuscript against drifting from the tables ([b419221](https://github.com/mpartovifar/the-price-of-calm/commit/b4192219e2e4c78bbf1d217f3e2e9e8732c30068))
* guard the pre-registration against drift ([8726a0a](https://github.com/mpartovifar/the-price-of-calm/commit/8726a0a50724cf7389e62134c780ed4656c1a05a))
* guard the proposal against overclaiming ([284c94b](https://github.com/mpartovifar/the-price-of-calm/commit/284c94b718ef73ef909d986f902cec1004526319))
* guard the reference list against losing its verification status ([0b9d0fa](https://github.com/mpartovifar/the-price-of-calm/commit/0b9d0fa79510f3593a7e484a33f98313c67d3631))
* pin robustness findings for the BBC window ([ce855c3](https://github.com/mpartovifar/the-price-of-calm/commit/ce855c3a557fff6d3287c6b47cc34282cce66b38))
* pin the H&M peer-control findings ([4116d9f](https://github.com/mpartovifar/the-price-of-calm/commit/4116d9f9e2231187c06026cb0f651ee419357b51))
* pin the INE external-evidence findings ([37da27f](https://github.com/mpartovifar/the-price-of-calm/commit/37da27fd4173cc7886d39d62dbf3d7a444433bfb))
* pin the out-of-sample results and checksum the holdout data ([b288c36](https://github.com/mpartovifar/the-price-of-calm/commit/b288c36a8eac4605e341341b983dd9ee98b6dc1f))
* pin the panel findings and reproduce the published tables ([017334c](https://github.com/mpartovifar/the-price-of-calm/commit/017334c840b44d1b8ca6d7e603b06c589dc999da))
* pin v2 inference machinery and findings ([ad63331](https://github.com/mpartovifar/the-price-of-calm/commit/ad6333143dce697cf96ac2e0646ae2e242f0eca4))
* recover known effects in a simulated panel ([9e568d1](https://github.com/mpartovifar/the-price-of-calm/commit/9e568d1e9f43bb8c9345aaae34207eb399ae4ac8))
* verify raw data against recorded checksums ([0cd2eae](https://github.com/mpartovifar/the-price-of-calm/commit/0cd2eae70b0156b0b27f871fd707cc2170395801))

### Documentation

* add a guide for filling in the sourcing log ([da6d875](https://github.com/mpartovifar/the-price-of-calm/commit/da6d875969ee38530ac0b5b632e48b5d61f89339))
* add a novelty check of the closest existing literature ([4efdb62](https://github.com/mpartovifar/the-price-of-calm/commit/4efdb62d701a0826e41a14c8165b3cc6b793e523))
* add the author name to the supervisor proposal ([79de648](https://github.com/mpartovifar/the-price-of-calm/commit/79de6487ff80866d7c2b37357bf8cec972b51e45))
* add the defense dossier ([03fe914](https://github.com/mpartovifar/the-price-of-calm/commit/03fe914670319c386f76449baaab3cb458fc7643))
* add the thesis manuscript draft ([05780d7](https://github.com/mpartovifar/the-price-of-calm/commit/05780d796f411cc5104650c1fdd1d33105c90c22))
* describe the seven-tab dashboard and refresh counts ([62c09bb](https://github.com/mpartovifar/the-price-of-calm/commit/62c09bbe2ba8ed9df2e68ecbf07e380f9d1c1b94))
* document reproducibility tooling in both READMEs ([77dd463](https://github.com/mpartovifar/the-price-of-calm/commit/77dd4638b4c933ebc975deabd0bceb87687b3dcf))
* draft the supervisor proposal and the meeting agenda ([3f9c8be](https://github.com/mpartovifar/the-price-of-calm/commit/3f9c8be1a284d18e1ad53c702b46220170deb56f))
* generate CHANGELOG.md from the commit messages ([a7f4b98](https://github.com/mpartovifar/the-price-of-calm/commit/a7f4b982ff268c352890fce0e4b0301d068e4b3d))
* link the defense dossier and check its links ([6c7c6e6](https://github.com/mpartovifar/the-price-of-calm/commit/6c7c6e612425cdab315abd484d51d6e107a77bf3))
* link the manuscript and refresh the test count to 168 ([8e04db1](https://github.com/mpartovifar/the-price-of-calm/commit/8e04db1eff47078953236b1342665030860effaf))
* list the changelog in both READMEs' project tree ([b9a8580](https://github.com/mpartovifar/the-price-of-calm/commit/b9a85808bb99cba5112d75d437c299136afd75af))
* note in the sandbox that its H3 intuition was later qualified ([6c18a1d](https://github.com/mpartovifar/the-price-of-calm/commit/6c18a1d6646cda4da5deaf9d10a2384e8bfbb025))
* pre-register the out-of-sample test ([2c9daaf](https://github.com/mpartovifar/the-price-of-calm/commit/2c9daafff8426997adc9303af0883b660ecb18ad))
* pre-register the panel study design ([0dc01d7](https://github.com/mpartovifar/the-price-of-calm/commit/0dc01d7e9e421e7bab3f009d153b0fe0984966c2))
* record the holdout results ([ed288bc](https://github.com/mpartovifar/the-price-of-calm/commit/ed288bc67adce4b84f15c1b8cbb901251d3f0ed6))
* refresh the test count in the memoria notebook ([9feff6d](https://github.com/mpartovifar/the-price-of-calm/commit/9feff6d67352697458fbaa268dd733565b882e5f))
* refresh the test count to 169 ([29b6e82](https://github.com/mpartovifar/the-price-of-calm/commit/29b6e829ff3f646746c32ef905e2ef55f1ddf486))
* refresh the test count to 193 ([d7a3f40](https://github.com/mpartovifar/the-price-of-calm/commit/d7a3f40b912619cd6cb5da89210d9754f4c9aadc))
* refresh the test count to 197 ([dc9abd2](https://github.com/mpartovifar/the-price-of-calm/commit/dc9abd2e16daf39ff40ff96749ab099de6057eff))
* regenerate CHANGELOG.md with the panel study and thesis commits ([ef82205](https://github.com/mpartovifar/the-price-of-calm/commit/ef822058d665eb58f74c8e100b5a165b9ab10534))
* regenerate CHANGELOG.md with the proposal ([452b64b](https://github.com/mpartovifar/the-price-of-calm/commit/452b64b871d7c0750c4e42d9eaa8d1a7d519d525))
* regenerate CHANGELOG.md with the reference check ([911c39f](https://github.com/mpartovifar/the-price-of-calm/commit/911c39fa7d9f85d23eacb23fd9362456edde9996))
* regenerate CHANGELOG.md with the sourcing log ([3391506](https://github.com/mpartovifar/the-price-of-calm/commit/33915069263704dc282273ff48ef133d39a4c9a1))
* replace the v1 video poster with the final-results infographic ([4ff7d08](https://github.com/mpartovifar/the-price-of-calm/commit/4ff7d086509fa1af681f263b35e66216ea376cca))
* report BBC window robustness results in both READMEs ([6ec6a0f](https://github.com/mpartovifar/the-price-of-calm/commit/6ec6a0fcdd25548e29172c724b9987d897a90a47))
* report the H&M peer control in both READMEs ([8207eb4](https://github.com/mpartovifar/the-price-of-calm/commit/8207eb4fa2fcef67002f7048ec0c5d3cfe962c07))
* report the INE external evidence in both READMEs ([64fc99f](https://github.com/mpartovifar/the-price-of-calm/commit/64fc99fd12d1063a31384e7c61d922e59b1bd585))
* report the panel study in both READMEs and the defense dossier ([cf76d6c](https://github.com/mpartovifar/the-price-of-calm/commit/cf76d6c7512ac624e0b7614a3da2b5182bcd5972))
* report the v2 inference re-test in both READMEs ([e511752](https://github.com/mpartovifar/the-price-of-calm/commit/e5117524eaec1cae58e53b43b0bc5234a7ce99b3))
* specify how the monthly returns of the panel study are built ([24fbafa](https://github.com/mpartovifar/the-price-of-calm/commit/24fbafad2dccb095cddb9204a9a8ee1617bc18ad))
* update the memoria notebook with the v2 and holdout results ([49e00aa](https://github.com/mpartovifar/the-price-of-calm/commit/49e00aa0d6484594adb021d32dcf01a193cc820e))
* verify the thesis references against Crossref and add the BibTeX ([81cdf72](https://github.com/mpartovifar/the-price-of-calm/commit/81cdf727d0ea7b8e76d4ca5c6ea97a3b45a8527a))

### Build System

* add conventional-changelog config and make changelog ([f431ef1](https://github.com/mpartovifar/the-price-of-calm/commit/f431ef15c7ccc2a47f7dd81499ba00472918d656))
* add make sourcing and make sourcing-strict ([b5ad8e7](https://github.com/mpartovifar/the-price-of-calm/commit/b5ad8e7580362a0cc19269ef02a79a582b3ed936))
* add pinned lock file and Makefile ([6502624](https://github.com/mpartovifar/the-price-of-calm/commit/65026248b7d8a61d654b5152f60e7165954bd409))
* add the --panel flag, make panel and python-calamine ([fb0a501](https://github.com/mpartovifar/the-price-of-calm/commit/fb0a50101e053ee72989b9fa5287029101c914b9))

### Continuous Integration

* lint with ruff before running the tests ([1012e5b](https://github.com/mpartovifar/the-price-of-calm/commit/1012e5bc6eea417a8de62135879b4e0eea0392d2))
* run test suite on push and pull requests ([f26ef29](https://github.com/mpartovifar/the-price-of-calm/commit/f26ef29368dbdf93547e887ba4336be3accdc4d7))

### Style

* add ruff config and fix lint findings ([7fd14e5](https://github.com/mpartovifar/the-price-of-calm/commit/7fd14e5cf3dbf94c210af43187c5f3cd1fcf73b7))

### Chores

* commit generated robustness tables ([9dd81b7](https://github.com/mpartovifar/the-price-of-calm/commit/9dd81b72f588b92fef15f40440dee5e7541f4759))
* import project as presented at The Bridge bootcamp ([9f7cc15](https://github.com/mpartovifar/the-price-of-calm/commit/9f7cc15dd55df7f50a261f875c7c33fc4bb3f1fb))
