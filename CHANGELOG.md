## 2.0.0-unreleased (2026-11-27)

### Features

* **analysis:** read report tables back from markdown ([93acf91](https://github.com/mpartovifar/the-price-of-calm/commit/93acf9142185983a1cddf5e9db0d02a29850957e))
* **app:** add a v2 and out-of-sample tab to the dashboard ([d21182e](https://github.com/mpartovifar/the-price-of-calm/commit/d21182ea32f7f816456ae87ca847ab38aa9d1063))
* **config:** add the panel study parameters ([1bf8cfc](https://github.com/mpartovifar/the-price-of-calm/commit/1bf8cfca9819bd997232379fc6621121bec307ad))
* **external:** check the BBC window against INE weddings and clothing sales ([dfebcd3](https://github.com/mpartovifar/the-price-of-calm/commit/dfebcd317b136cbae56df447b73b672d5f5894f7))
* **holdout:** add frozen holdout data and run the pre-registered tests ([96533bf](https://github.com/mpartovifar/the-price-of-calm/commit/96533bfb38f232d546e1f293bd4acb816acbdb8e))
* **holdout:** add the pre-registered out-of-sample runner ([15f2a40](https://github.com/mpartovifar/the-price-of-calm/commit/15f2a401662f099cf1cd6c014f93005ebbb99d94))
* **inference:** re-test hypotheses with HAC errors and calendar controls ([16389ee](https://github.com/mpartovifar/the-price-of-calm/commit/16389ee5a39ca88b7962d937863934a8129b0d53))
* **ingestion:** cache the Inditex corporate calendar ([b346c84](https://github.com/mpartovifar/the-price-of-calm/commit/b346c845afe39ca58797d033c8a17cfb3d9523c7))
* **panel:** add an exploratory volatility decomposition and record the results ([89875d0](https://github.com/mpartovifar/the-price-of-calm/commit/89875d0efb6764d5aced445af0aa06a37060b164))
* **panel:** add frozen panel data and run the pre-registered tests ([704ffe6](https://github.com/mpartovifar/the-price-of-calm/commit/704ffe6f90603e35b0504c883e1205727d34b557))
* **panel:** add studies A, B and C and the pre-registered decision rules ([6bf0ad1](https://github.com/mpartovifar/the-price-of-calm/commit/6bf0ad183728da828254a266d19aed08eb4dced4))
* **panel:** add the panel data layer and factor loaders ([b537dfb](https://github.com/mpartovifar/the-price-of-calm/commit/b537dfb073e20f965005da3873330cfdd30d4bd0))
* **peers:** add H&M as a same-model control for the BBC window ([a6e4ecd](https://github.com/mpartovifar/the-price-of-calm/commit/a6e4ecd8178d216ddb78dc7d8fb2691f3dec07e1))
* **presentation:** build the deck and infographic in English, Spanish and German ([a697d48](https://github.com/mpartovifar/the-price-of-calm/commit/a697d48d3859f9d8fc6f950e963706e1cd519261))
* **sourcing:** add the sourcing-evidence log validator and an empty template ([1d8fb28](https://github.com/mpartovifar/the-price-of-calm/commit/1d8fb28bdd763c8a92f73b244b91cd60d891ebea))
* test BBC window against placebo windows and by season ([bfe461a](https://github.com/mpartovifar/the-price-of-calm/commit/bfe461a4828164a90adc7a13e44882d5598e348a))
* **thesis:** build the manuscript as one PDF ([96383a1](https://github.com/mpartovifar/the-price-of-calm/commit/96383a1029f5a660e4440995a6b5352697451786))

### Bug Fixes

* **app:** show H3 as not established and add the v2 caveat ([c801352](https://github.com/mpartovifar/the-price-of-calm/commit/c801352bc3a53c3eba39ef56ad4f922590e97d6b))
* keep the novelty check statuses in the form the guard test accepts ([541f433](https://github.com/mpartovifar/the-price-of-calm/commit/541f433d0deaedd2f9ba50e6d6a785feb9784496))

### Refactoring

* let calendar download and volume models take any ticker ([f6c1a12](https://github.com/mpartovifar/the-price-of-calm/commit/f6c1a12ac567268306f03aeb27db4dceae551dd1))
* remove four unused names ([f8705f1](https://github.com/mpartovifar/the-price-of-calm/commit/f8705f1af357a7a29fca3aeb664061b99bd209df))

### Tests

* cover the dashboard's v2 tab and the corrected H3 card ([f2b6339](https://github.com/mpartovifar/the-price-of-calm/commit/f2b633920cfa7a30bd04bfd31a04397317cd5a7d))
* cover the sourcing log validator ([f9155b3](https://github.com/mpartovifar/the-price-of-calm/commit/f9155b304032d9ee980b3bf83943d8ce8fb44398))
* cover the three-language READMEs and decks ([286b6a4](https://github.com/mpartovifar/the-price-of-calm/commit/286b6a48ec186d40e71dcc2b6eba9bda52408f63))
* fail if any tracked file is unreachable from a README ([04092fa](https://github.com/mpartovifar/the-price-of-calm/commit/04092fa1f66748e55d8a1906bb9c03fadb129396))
* guard the manuscript against drifting from the tables ([c7d1190](https://github.com/mpartovifar/the-price-of-calm/commit/c7d1190bacacbcc76525ad286d1998057780032b))
* guard the pre-registration against drift ([d00af9c](https://github.com/mpartovifar/the-price-of-calm/commit/d00af9c57d1d1405c0916d16df143bc36bcf5af0))
* guard the proposal against overclaiming ([07a4182](https://github.com/mpartovifar/the-price-of-calm/commit/07a4182ecb928f9dbb5b27ba9152d18564f7f9d1))
* guard the reference list against losing its verification status ([20ee439](https://github.com/mpartovifar/the-price-of-calm/commit/20ee439ea2c127e8336a073e24b5fe330a6c16b4))
* let the sourcing log hold evidence while the generated template stays empty ([fa2b8b8](https://github.com/mpartovifar/the-price-of-calm/commit/fa2b8b89663956c43e5169f994d36b3f0086fd9c))
* pin robustness findings for the BBC window ([89a57d3](https://github.com/mpartovifar/the-price-of-calm/commit/89a57d3592a5862c2cdd14749f961c733632acf1))
* pin the H&M peer-control findings ([33c1abf](https://github.com/mpartovifar/the-price-of-calm/commit/33c1abf2aa19875045b1a8bd64f06f109c73058e))
* pin the INE external-evidence findings ([2811f2b](https://github.com/mpartovifar/the-price-of-calm/commit/2811f2bdeb942a7e0f6b2ddc6627b09c7d9b1e36))
* pin the out-of-sample results and checksum the holdout data ([d5fafe6](https://github.com/mpartovifar/the-price-of-calm/commit/d5fafe6b9be024cb511d82ece9d147fd7ae0268f))
* pin the panel findings and reproduce the published tables ([0ebb92c](https://github.com/mpartovifar/the-price-of-calm/commit/0ebb92c3dc4c18c9d158512852863d0c43d1c22f))
* pin v2 inference machinery and findings ([a55940c](https://github.com/mpartovifar/the-price-of-calm/commit/a55940c7756452df81680bdca3967878306036bd))
* recover known effects in a simulated panel ([34fce74](https://github.com/mpartovifar/the-price-of-calm/commit/34fce749275bdb57855a4f837d01df34323013c5))
* require the conclusions section as the last part of each README ([7e22187](https://github.com/mpartovifar/the-price-of-calm/commit/7e221877a7b1823cdfd6a76bcfcecca1bc80e71b))
* verify raw data against recorded checksums ([95eeb2d](https://github.com/mpartovifar/the-price-of-calm/commit/95eeb2d0efb17b691ff12648953f9a38281ca0a6))

### Documentation

* add a guide for filling in the sourcing log ([32e7371](https://github.com/mpartovifar/the-price-of-calm/commit/32e73716031c582b5cb9d6ab1edb714459ae44d5))
* add a kanban and a draft sample list for the cross-section ([89042e5](https://github.com/mpartovifar/the-price-of-calm/commit/89042e556edb9d77febcab027715a06d726e96a3))
* add a novelty check of the closest existing literature ([53015b8](https://github.com/mpartovifar/the-price-of-calm/commit/53015b8dfe45703fa0394f27c939f297540c76d9))
* add literature notes and update the novelty check after reading the papers ([1029659](https://github.com/mpartovifar/the-price-of-calm/commit/1029659b5551245555b2129127ecb04820ea8b31))
* add the author name to the supervisor proposal ([730d1bd](https://github.com/mpartovifar/the-price-of-calm/commit/730d1bd9c7499fe958029d2c1d90827728690599))
* add the defense dossier ([a97cbf7](https://github.com/mpartovifar/the-price-of-calm/commit/a97cbf7b1f7cbb42025fad919ea4b5ef856a7511))
* add the reshoring-suppliers paper and registered-reports guidelines to the notes ([d67b8fb](https://github.com/mpartovifar/the-price-of-calm/commit/d67b8fb53509518a9bf4fec1f5d682d9707d1309))
* add the thesis manuscript draft ([726e6ed](https://github.com/mpartovifar/the-price-of-calm/commit/726e6ed78cace86c33fcf060e70f02851bbe40bf))
* adopt the author's decisions on proximity, classes and the claim ([627b6b5](https://github.com/mpartovifar/the-price-of-calm/commit/627b6b52f095db3faf41044106890a659060c9cd))
* describe the seven-tab dashboard and refresh counts ([c6882f4](https://github.com/mpartovifar/the-price-of-calm/commit/c6882f4e8149244cff497be1c49fb75fd5dc84c9))
* document reproducibility tooling in both READMEs ([84d91d3](https://github.com/mpartovifar/the-price-of-calm/commit/84d91d3e1b7c14dfd8616681338a03803ee3641d))
* draft the supervisor proposal and the meeting agenda ([424e13a](https://github.com/mpartovifar/the-price-of-calm/commit/424e13ac939f100b3fd86dbf27eb464bc7e91041))
* draft the v4 pre-registration with power and an equivalence margin ([208cb06](https://github.com/mpartovifar/the-price-of-calm/commit/208cb064c18356cea29bfe67a5f40aa173f3083c))
* end each README with a clear conclusions section ([6e6b634](https://github.com/mpartovifar/the-price-of-calm/commit/6e6b634bbf21c0d66b4bb3994232ad599b866f48))
* fill the sourcing-evidence log from the 2025 annual reports ([d691d3f](https://github.com/mpartovifar/the-price-of-calm/commit/d691d3ffdd184eac2a774400ae54323f675d0b94))
* generate CHANGELOG.md from the commit messages ([f4d22a1](https://github.com/mpartovifar/the-price-of-calm/commit/f4d22a1e8c7bb191b25fc9f0b19b49eb93f4173b))
* link the defense dossier and check its links ([579acde](https://github.com/mpartovifar/the-price-of-calm/commit/579acde14f6fdf37bb4e9d14e87b3d0cecd73b92))
* link the manuscript and refresh the test count to 168 ([6c5c1ec](https://github.com/mpartovifar/the-price-of-calm/commit/6c5c1ec517f196e359bf3e4baf401a8bafbd8d50))
* list the changelog in both READMEs' project tree ([42e8253](https://github.com/mpartovifar/the-price-of-calm/commit/42e8253e1f43aaf1f58577d154c73d7b26ea807c))
* list the v4 pre-registration draft in both READMEs ([899c8a5](https://github.com/mpartovifar/the-price-of-calm/commit/899c8a58d9bc6c3313e42c6c2e97bdd407bb1079))
* make the README index complete in all three languages ([6cc3e22](https://github.com/mpartovifar/the-price-of-calm/commit/6cc3e223da12fcd8fc29b51f6aa2e5f0bb8672b4))
* mark the project as ongoing and link every key file from the READMEs ([966ae2b](https://github.com/mpartovifar/the-price-of-calm/commit/966ae2bb19ddc068798a51f50aa262f81ff2e8cd))
* note in the sandbox that its H3 intuition was later qualified ([7a50bcb](https://github.com/mpartovifar/the-price-of-calm/commit/7a50bcba99099dac82baeb80575cf1b9d74e68aa))
* pre-register the extension to the 2027 and 2028 seasons ([c0c0b20](https://github.com/mpartovifar/the-price-of-calm/commit/c0c0b208239233d91543bb4d33451532eb91fefb))
* pre-register the out-of-sample test ([129857d](https://github.com/mpartovifar/the-price-of-calm/commit/129857d67401d007773512150c0fc3cc8cb182b4))
* pre-register the panel study design ([8c7d102](https://github.com/mpartovifar/the-price-of-calm/commit/8c7d1025f58aaf01dc3c8fb8fc408a6577f7022f))
* record the ASOS sourcing dispute as a deviation note ([7a65b1b](https://github.com/mpartovifar/the-price-of-calm/commit/7a65b1b0405ee889782695e1e1ffd9ea3fb5b905))
* record the author's review of the sourcing log ([9b97e17](https://github.com/mpartovifar/the-price-of-calm/commit/9b97e1730e1512c6744dc8695a05d03e39bde177))
* record the holdout results ([8da37e4](https://github.com/mpartovifar/the-price-of-calm/commit/8da37e4aad239a443b7b2aa7511e08432c9356f9))
* refresh the test count in the memoria notebook ([0ab76e3](https://github.com/mpartovifar/the-price-of-calm/commit/0ab76e3bf06a98969a94b981ab65f9be0653a7b6))
* refresh the test count to 169 ([fd9062b](https://github.com/mpartovifar/the-price-of-calm/commit/fd9062b7142122746ae772c27bfe1539bf9d475b))
* refresh the test count to 193 ([4663a0b](https://github.com/mpartovifar/the-price-of-calm/commit/4663a0b9cb980612939c70a551257b339619d2ef))
* refresh the test count to 197 ([e9d37d6](https://github.com/mpartovifar/the-price-of-calm/commit/e9d37d61809389104430502269a63f2d5c098b7c))
* regenerate CHANGELOG.md with the author name commit ([dc9b9b7](https://github.com/mpartovifar/the-price-of-calm/commit/dc9b9b71796357f8382fca88652be75fff59ea57))
* regenerate CHANGELOG.md with the author review commit ([4968d9d](https://github.com/mpartovifar/the-price-of-calm/commit/4968d9d418c5b47cc73d1a0203154716d305cf8e))
* regenerate CHANGELOG.md with the kanban, sample list and thesis PDF ([c177d42](https://github.com/mpartovifar/the-price-of-calm/commit/c177d4208f88aced89c3669bfe64e9906c2fad8e))
* regenerate CHANGELOG.md with the literature, cleanup and v4 draft commits ([f5dca8b](https://github.com/mpartovifar/the-price-of-calm/commit/f5dca8b47956f694fc5ec110f17cbd5503ef61ae))
* regenerate CHANGELOG.md with the panel study and thesis commits ([d283ec2](https://github.com/mpartovifar/the-price-of-calm/commit/d283ec28d922d23627f07a025bae850e60b7c62b))
* regenerate CHANGELOG.md with the precision and extension commits ([cf45ef2](https://github.com/mpartovifar/the-price-of-calm/commit/cf45ef2a2add09468a18bd61b05fa1912a057c35))
* regenerate CHANGELOG.md with the proposal ([1548ef7](https://github.com/mpartovifar/the-price-of-calm/commit/1548ef7931cc3eef424c7f75e4c8a3d98cc8df32))
* regenerate CHANGELOG.md with the README index commits ([28a63c0](https://github.com/mpartovifar/the-price-of-calm/commit/28a63c08b6ca289398b2887fadb343b8774b5dfb))
* regenerate CHANGELOG.md with the reference check ([a74bc81](https://github.com/mpartovifar/the-price-of-calm/commit/a74bc81f901ffed4ab6409753828933f257e3987))
* regenerate CHANGELOG.md with the restructure commits ([d3baede](https://github.com/mpartovifar/the-price-of-calm/commit/d3baedef412169a19fb1535c6b89da33f5590b1f))
* regenerate CHANGELOG.md with the rewritten commit hashes ([5827f6b](https://github.com/mpartovifar/the-price-of-calm/commit/5827f6bc7d943ea21b4e8bb084df3e88d4123aa8))
* regenerate CHANGELOG.md with the sourcing log ([79a3dea](https://github.com/mpartovifar/the-price-of-calm/commit/79a3dea6f344bc3dc7b755ec2b37bae51354bad8))
* regenerate CHANGELOG.md with the sourcing log commits ([c5a515f](https://github.com/mpartovifar/the-price-of-calm/commit/c5a515fc2502fbec0713369298b768c90c7b7d12))
* remove the last mentions of a supervisor ([9293a79](https://github.com/mpartovifar/the-price-of-calm/commit/9293a79d278d8a6b6add5897d26afc832ac0f66a))
* remove the supervisor material and rewrite the proposal for no supervisor ([45183fe](https://github.com/mpartovifar/the-price-of-calm/commit/45183fedc91fc6e0fb24d6e4cfc120ef449c1b75))
* replace the v1 video poster with the final-results infographic ([e93c8f4](https://github.com/mpartovifar/the-price-of-calm/commit/e93c8f410947f39257e7623b73d7c9f3c535ba0c))
* report BBC window robustness results in both READMEs ([a9dc989](https://github.com/mpartovifar/the-price-of-calm/commit/a9dc989eea1e8014e364cdd88c37ef110ec6e35e))
* report the H&M peer control in both READMEs ([ecdea19](https://github.com/mpartovifar/the-price-of-calm/commit/ecdea190b8cba56bff7dfbc6a4586356d239f4d4))
* report the INE external evidence in both READMEs ([67269eb](https://github.com/mpartovifar/the-price-of-calm/commit/67269eb7445caffe51f7af5f0cbbc49a4c391cfa))
* report the panel study in both READMEs and the defense dossier ([76752cf](https://github.com/mpartovifar/the-price-of-calm/commit/76752cfbb9c2a42bf1158bdf30e711e04bb7afa4))
* report the v2 inference re-test in both READMEs ([4d33d32](https://github.com/mpartovifar/the-price-of-calm/commit/4d33d322478baba96b086fe609c0b5d88c80ecf8))
* rewrite the READMEs short and precise in English, Spanish and German ([01dfe63](https://github.com/mpartovifar/the-price-of-calm/commit/01dfe63d17e9e0a36a7a8407b997bd875aac4ccf))
* specify how the monthly returns of the panel study are built ([131eff1](https://github.com/mpartovifar/the-price-of-calm/commit/131eff1c41b79c3b356f3874949b61b51aaafd75))
* state the detectable effect sizes in the READMEs and the deck ([3dffd29](https://github.com/mpartovifar/the-price-of-calm/commit/3dffd291fb8dea10e9f876097ce7127d36879e2b))
* state the limits of the literature and sourcing work ([a312b1d](https://github.com/mpartovifar/the-price-of-calm/commit/a312b1d9e880dc86bed8994d1fe2dc372b0ed620))
* update the limits and the v4 draft for the machine-reviewed sourcing log ([2955695](https://github.com/mpartovifar/the-price-of-calm/commit/2955695bad6c188cb988802ae7cf0173a318f5c6))
* update the memoria notebook with the v2 and holdout results ([acad4e6](https://github.com/mpartovifar/the-price-of-calm/commit/acad4e6f480ef85e503387748cc8305c605d7b27))
* verify the thesis references against Crossref and add the BibTeX ([8338917](https://github.com/mpartovifar/the-price-of-calm/commit/8338917cc46b96cd8d393fac4441b5c5e98e3da3))

### Build System

* add conventional-changelog config and make changelog ([da90273](https://github.com/mpartovifar/the-price-of-calm/commit/da90273bcc632156ab4c1047bca36e1993ed2b93))
* add make sourcing and make sourcing-strict ([62b1c5d](https://github.com/mpartovifar/the-price-of-calm/commit/62b1c5d1d1e0909e373f0370595e86b7fe079a94))
* add pinned lock file and Makefile ([a5797cb](https://github.com/mpartovifar/the-price-of-calm/commit/a5797cb8919e3d0886966913dff5a34c1f6b479c))
* add the --panel flag, make panel and python-calamine ([0dd73dd](https://github.com/mpartovifar/the-price-of-calm/commit/0dd73ddd727d79e8e9f6047abfadbebd5a308e38))

### Continuous Integration

* lint with ruff before running the tests ([38fc35c](https://github.com/mpartovifar/the-price-of-calm/commit/38fc35c3169c95c39a672205af31491d0526263b))
* run test suite on push and pull requests ([8aa2e1a](https://github.com/mpartovifar/the-price-of-calm/commit/8aa2e1af13e78765f6da2f8ab1a8fe87003239d0))

### Style

* add ruff config and fix lint findings ([78a82ef](https://github.com/mpartovifar/the-price-of-calm/commit/78a82ef1851c25ef0800893bf812b85756d1eead))
* fix the lint findings in the reference-check script ([5c9a327](https://github.com/mpartovifar/the-price-of-calm/commit/5c9a3278c968b7d371d744a741c471f93304bc30))

### Chores

* commit generated robustness tables ([ad3161a](https://github.com/mpartovifar/the-price-of-calm/commit/ad3161af501baeb37ed62419321656c61c344106))
* import project as presented at The Bridge bootcamp ([79cd49b](https://github.com/mpartovifar/the-price-of-calm/commit/79cd49b9f112869febef49a86dd03b1dc0e610b9))
* remove the setup guides, the pylance note and the old poster and infographic ([d667d8b](https://github.com/mpartovifar/the-price-of-calm/commit/d667d8b95b97f6d215ee3462537d39f6534bc1d4))
