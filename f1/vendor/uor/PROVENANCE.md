# UOR Lean dependency provenance

**Package:** `uor`  
**Upstream:** `https://github.com/UOR-Foundation/UOR-Framework`  
**Tag:** `v0.5.2`  
**Resolved revision:** `392c7f91e202cf7d119997ac14497444416ed2ce`  
**Vendored subtree:** `lean4/`, plus the package `lakefile.lean`, `lean-toolchain`, and empty `lake-manifest.json`.  
**Reason:** the upstream repository is not publicly reachable from a clean CI checkout, so the exact pinned Lean sources are committed here for offline, reproducible builds (ADR-0010).

No source file below is edited. Any update requires a new ADR and a same-change `tools.lock` refresh.

| File | SHA-256 |
| :--- | :--- |
| `lake-manifest.json` | `92b12c85a5e83bf661fd1a995642c8be182bfbf7ae7dfdd8e8889da2a951b055` |
| `lakefile.lean` | `af32af2d47bb98240ac69f3ca5af8cf1bd15e911909f8d3b5fbd5b6d965719ac` |
| `lean-toolchain` | `b3f7d43e005c36e7980721171c8809899ec3c0bc338f35568f54606beb7149a8` |
| `lean4/.uor-unproven.json` | `9abbf8dfb9f199ccaa66e7e49020491855f37ba29fd0ab35094061b38a611f69` |
| `lean4/LICENSE` | `c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4` |
| `lean4/README.md` | `a3877df1709434a0a340b90c15640069dce1de799446f21c9fcc0ff370e6a5d3` |
| `lean4/UOR/Enforcement.lean` | `05ac9d8fc3eeb7b6f9526af1f5eca315c829f36122bcaaea7ca98f72a0fb5734` |
| `lean4/UOR/Enums.lean` | `75e9a71149db0903cd40ddced5a84f0e4f76f1a6206091880eeabf4304d8e764` |
| `lean4/UOR/Examples.lean` | `e52969a9c75208474c0e6942a4680a33ce9dcea084d38d392023f004cf22722c` |
| `lean4/UOR/Individuals/Cohomology.lean` | `0315e27577f37dab5aef971e29f864b666780c19e3aa95dfe93c619a27a1871c` |
| `lean4/UOR/Individuals/Conformance_.lean` | `68225db19e9c5211a2c7c2aa0d31c51087d9db5570e00dc1bde2b75594534de4` |
| `lean4/UOR/Individuals/Convergence.lean` | `cb463823baf356dfeeba42c411b79b73e37a71b7b2bea36ea2f829f8e7b23768` |
| `lean4/UOR/Individuals/Division.lean` | `85f2741345f228d9084ac6d049431b62c87c137598434539a37281e8fc033bf1` |
| `lean4/UOR/Individuals/Foundation.lean` | `7b1b91256087f1daf70c36f18cf463fa7f439a492ba3a1a3f1c4c2761f77207a` |
| `lean4/UOR/Individuals/Homology.lean` | `dc5869f02c1fe9ed59c84bfe00432a8c1efe55df4d6d64671de55f8a8ced8a2d` |
| `lean4/UOR/Individuals/Morphism.lean` | `0865e12d09a3a74eef97bc7c0f4193099db99664db4138ec88378274125c651a` |
| `lean4/UOR/Individuals/Observable.lean` | `e0f02f79391378548d91ca847c579aa8b3b8e1c2a42f3b3056b17fb3bfbf0f0e` |
| `lean4/UOR/Individuals/Op.lean` | `4cc55e18d325b5fdb620906b681e1023c6947f36d86b7a25a428449ce57cc628` |
| `lean4/UOR/Individuals/Predicate.lean` | `9980743d4f383108ea6ecfa3f1856023c36b77d8a62889980052f2c491329a76` |
| `lean4/UOR/Individuals/Proof.lean` | `37a9837a9fa325c86e33529ef75c3faf2b78bfd5492b41c2e85e3ad74aaaa96e` |
| `lean4/UOR/Individuals/Reduction.lean` | `572494cfe28f7490053b37fb82b39200a3140a14ffda691bdc033734c23b2a11` |
| `lean4/UOR/Individuals/Resolver.lean` | `9339b530dea92c1f18e6cb144b5510456d4e793fa85f8293ab29d3f4c3ce8c46` |
| `lean4/UOR/Individuals/Schema.lean` | `73ed05e40851ce30670ee9c31a0ae0cb4a0db927eaf0ee03201a196f79f31856` |
| `lean4/UOR/Individuals/State.lean` | `19fa5d0225fbce8293e6790fa3932afecc04bfed49027951345d555a8deef855` |
| `lean4/UOR/Individuals/Trace.lean` | `663fd00a296b294e6633e4537f528c7b548cba6c2ecb9a13e293a093b7d182c5` |
| `lean4/UOR/Individuals/Type_.lean` | `4f3b3e3d8c2152ef54762811f72eb6c5c4c5d27702b1a3176dd81fd81443dd0b` |
| `lean4/UOR/Individuals.lean` | `9f449d50cf0f5e50fc018320600f70eec95fadd0e4d0dc0606703fa9b4092cf8` |
| `lean4/UOR/Pipeline.lean` | `2be0e7b98739640ebfbf1b368904da4990239d7c949f652c7f055e687decc6be` |
| `lean4/UOR/Prelude.lean` | `42e367925a56ccfb562aee7229978796dc208053d250cd346d32ec6439069549` |
| `lean4/UOR/Primitives.lean` | `9cccf7e691b6703cd449d4cc4ec71cc410f68a9bd9f9cf8365b5c687e748d2dc` |
| `lean4/UOR/Structures.lean` | `13d3bdc6f84607d6699de1c9080b3282f0fa3604948b1a6ada968021c8cda87b` |
| `lean4/UOR/Test.lean` | `75047766c547700877a337cdbbdf032c983fb37074a7ecdd5d27f324ad95ae57` |
| `lean4/UOR.lean` | `f577e9835a2e9a302ab20c4711c53e8eff1e611ebd3a5f6d7d18ca6d68a1f356` |
