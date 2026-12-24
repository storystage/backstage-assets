# Poly Haven originals

The Poly Haven models `sources/polyhaven.json` ships: 33 (storystage2's spec 17), as fetched on 20 November 2026: plants, pot plants and planters, trees, a stump and a log, rocks and boulders, a shell, a rat, and fruit and vegetables, the owner's choice of 21 Nov 2026 from a sheet of the picks as the build would ship them. All are **CC0** ([polyhaven.com/license](https://polyhaven.com/license); storystage2's `docs/legal/licence-audit.md`: Poly Haven, ship). Each is credited by its makers in `backstage.json`, though CC0 asks for no credit.

Each folder is the model's 1K glTF with its buffer and textures, byte for byte as Poly Haven's API listed them (`api.polyhaven.com/files/<id>`), each file checked against the API's MD5 when fetched. The API's terms ask for a User-Agent naming the client; the tools send a generic one. They are kept here so the build fetches exactly what was reviewed, pinned to the commit that added them.

Where a file holds several variants side by side (the plants, the bananas, the branches, the mossy rocks), the source list's `exclude` keeps the one the owner saw.

Ten more were fetched the same way on 24 December 2026, the owner's choice of that day, for things Alice's worlds have and Backstage doesn't: chairs, armchairs, a clock, a boombox, a microwave, a box, a garden gnome and a bin. The clock's folder also has `vintage_grandfather_clock_01_no_glass.gltf`, S4's copy of its glTF without the pane over the dial: the file gives the glass no transparency, so it hid the dial. The source list's `cover` paints out a maker's badge and the brand on the cassette of the boombox, and its `exclude` leaves out the rusty bin that comes with the clean one.

| Folder | Poly Haven asset | By | Page | File | SHA-256 |
|---|---|---|---|---|---|
| `anthurium_botany_01` | Anthurium Botany 01 | Rob Tuytel and Rico Cilliers | [page](https://polyhaven.com/a/anthurium_botany_01) | `anthurium_botany_01.bin` | `6a23daf128e297ad99e984bec11bdea3c6eab64e52d07cbdc948ace5a05b2e25` |
|  |  |  |  | `anthurium_botany_01_1k.gltf` | `6b3f6b8eda6cc0edfefd6a58f6758ef6538c35b2ca2a76189383f23b246dd8c6` |
|  |  |  |  | `textures/anthurium_botany_01_arm_1k.jpg` | `88d9ce05e4b301ae9cd5b479459262c4690a3ee2de80a8f5e18a288ff5e96bee` |
|  |  |  |  | `textures/anthurium_botany_01_diff_1k.jpg` | `f759421f00e848d7d2915b409d98c6311cc601e4be17d4155e0852429fa4993e` |
|  |  |  |  | `textures/anthurium_botany_01_nor_gl_1k.jpg` | `f0cf940590733a2a5a9b0db362bd093c39b28405c66b1d084aa203efe6f0d3fc` |
| `calathea_orbifolia_01` | Calathea Orbifolia 01 | Rob Tuytel and Rico Cilliers | [page](https://polyhaven.com/a/calathea_orbifolia_01) | `calathea_orbifolia_01.bin` | `df1668bcb44914abac046217bbdae9867a3702198f7c374135f2b4456df8b038` |
|  |  |  |  | `calathea_orbifolia_01_1k.gltf` | `399130c01bfff6b493f885652112c3c841c3814b024a3d3c87773e0c5ab4f156` |
|  |  |  |  | `textures/calathea_orbifolia_01_arm_1k.jpg` | `df4ea4dfc74a6965476200cffea69886ac26d3c089f356a7b69518149ef585e0` |
|  |  |  |  | `textures/calathea_orbifolia_01_diff_1k.jpg` | `a105a093d74317a3853319a06fdc78cad2a13e353962298d2094195720b9b4a0` |
|  |  |  |  | `textures/calathea_orbifolia_01_nor_gl_1k.jpg` | `52aac88c18bf42c369aad9b2b5e41dbe58b015ca2fac7ff6ed4cb21147cb49c8` |
| `fern_02` | Fern 02 | Rob Tuytel and Rico Cilliers | [page](https://polyhaven.com/a/fern_02) | `fern_02.bin` | `fe1abb762bcbbc7ad9e86925c8080437a62add257d9280e9142fdc85c226e64c` |
|  |  |  |  | `fern_02_1k.gltf` | `33974295ee19670af4877705fc7d91f33f42d6302f0d44a625e072271223031f` |
|  |  |  |  | `textures/fern_02_arm_1k.jpg` | `ebfb5d76ce9cbdaec20bcd22dce9b755f0b1b8650ef29ca13555e3e6961025d7` |
|  |  |  |  | `textures/fern_02_diff_1k.jpg` | `a828a6e7b4c01c826911e2eac4b3afc7457dab7b3b392a31c681ed88b7d50029` |
|  |  |  |  | `textures/fern_02_nor_gl_1k.jpg` | `45bce132c6e96a0864bc89ab5da51361ab3f4afa83a6669ae499ab5ca811f621` |
| `dandelion_01` | Dandelion 01 | Rob Tuytel and Rico Cilliers | [page](https://polyhaven.com/a/dandelion_01) | `dandelion_01.bin` | `ccff5a564f56a69374c09c25ae86c3684c46329309b4eef4569255b1ad54bdd0` |
|  |  |  |  | `dandelion_01_1k.gltf` | `68f804fe29f641f37b03c470cf9065d34aacd1b4f580ed6f35385626c2bb42b7` |
|  |  |  |  | `textures/dandelion_01_arm_1k.jpg` | `dad70c20756581fd795548f52a23580d94a2af538664dbbfe64e66a76e4eebb6` |
|  |  |  |  | `textures/dandelion_01_diff_1k.jpg` | `17e49d535dfce890e539038a80eaa77d90dab5f1781350266dd8f736ee7370d6` |
|  |  |  |  | `textures/dandelion_01_nor_gl_1k.jpg` | `fd69513a4803145f634b5ace49fed8709e454b3026d060687071757a72c33250` |
| `flower_gazania` | Flower Gazania | James Ray Cock and Jenelle van Heerden | [page](https://polyhaven.com/a/flower_gazania) | `flower_gazania.bin` | `a3864c51fce2dacb01629a0c364730e5988ac5a7a937acc0e2635c946d786797` |
|  |  |  |  | `flower_gazania_1k.gltf` | `73c7f4094f2ad78ddfbe6373f8372ddb736a5d9fc6485db08ae32301edc95a24` |
|  |  |  |  | `textures/flower_gazania_arm_1k.jpg` | `80800dca73ad66b8c51b089db771b7a15c9e57dfd959e0da5cde434b3d8151b4` |
|  |  |  |  | `textures/flower_gazania_diff_1k.jpg` | `9d3022ebe7bfe0493a3e46aad87ea4746ea51df8c8b3e19294f1bb718a3147bb` |
|  |  |  |  | `textures/flower_gazania_nor_gl_1k.jpg` | `802d0f9234ccd778c537b3b5ea3714f219d73a80ab794ea77271ab47dbbc9789` |
| `nettle_plant` | Nettle Plant | Rob Tuytel and Rico Cilliers | [page](https://polyhaven.com/a/nettle_plant) | `nettle_plant.bin` | `24810f9d80b5fafdd71e1599b0cc81afa3eb9b744cfa8bf388c5e9f30271ba46` |
|  |  |  |  | `nettle_plant_1k.gltf` | `45baafa16feb0017e6a46712e2aa7afe7841fd00905075ead8316a5fc8314b0e` |
|  |  |  |  | `textures/nettle_plant_arm_1k.jpg` | `8fb33e5e939b4e089f08c867bf449d9e27aa32af94990c3cad1a89dcabd44f14` |
|  |  |  |  | `textures/nettle_plant_diff_1k.jpg` | `7172a9971818a18a7cb7ebaa144d9d2313b83d2a6180c9582000f7260542ea7b` |
|  |  |  |  | `textures/nettle_plant_nor_gl_1k.jpg` | `ab5d0cdc9a487a8874b6e9a11bf67ef90319f02bbd74579576198aca90b0fa85` |
| `periwinkle_plant` | Periwinkle Plant | Amal Kumar | [page](https://polyhaven.com/a/periwinkle_plant) | `periwinkle_plant.bin` | `f039855d84d59f764838285c2b041a5cf255d103afc856e219a62482826d9655` |
|  |  |  |  | `periwinkle_plant_1k.gltf` | `df781eea76123fc6eee97e6e8d466743e3a5fb08e1a2c3f5025a57e090d2cc55` |
|  |  |  |  | `textures/periwinkle_plant_arm_1k.jpg` | `d964e2e1118c2ca88c137b45590f48d83d3471fef48e913cbd57bf7122bbe4a3` |
|  |  |  |  | `textures/periwinkle_plant_diff_1k.jpg` | `32d61084e6c07fa3ca8e03b35b347a12717f971efc90e8fe1185931ee2298c56` |
|  |  |  |  | `textures/periwinkle_plant_nor_gl_1k.jpg` | `36d2464e7500f741500228b955c1fb0f26d954e869bd26f93dd25c0fafc5087d` |
| `potted_plant_01` | Potted Plant 01 | Rico Cilliers | [page](https://polyhaven.com/a/potted_plant_01) | `potted_plant_01.bin` | `a8dd1f7ce75f50dc25bbedc20809da02ee4193815c155b883a329925fa5548f7` |
|  |  |  |  | `potted_plant_01_1k.gltf` | `23b30294407684b02f14800d6685bd8938da5d2111e17753ac8dd3c37d8c88a0` |
|  |  |  |  | `textures/potted_plant_01_leaves_diff_1k.jpg` | `b73891a0a606e139d0fcdd9e6fe503cd1210be3fc9c55fbd033941288231ccaa` |
|  |  |  |  | `textures/potted_plant_01_leaves_nor_gl_1k.jpg` | `2faa756e0ee2b8341c752b283b93599157bf56f4083a9f61b825cdfa0c7138ff` |
|  |  |  |  | `textures/potted_plant_01_leaves_rough_1k.jpg` | `765e3bd1bfdad39dd0d1cd755eafd1f9f1d46cbbb6013988cbfd1197de27a1f9` |
|  |  |  |  | `textures/potted_plant_01_pot_diff_1k.jpg` | `51c9d80e8abe585bd3dbcebe7cba1d3ed1a22b137c7cb66baf0e462c08dca312` |
|  |  |  |  | `textures/potted_plant_01_pot_nor_gl_1k.jpg` | `ec02e51751e0822d229d48bea1373b06e2675c3725ff04fd1f87ac516719e620` |
|  |  |  |  | `textures/potted_plant_01_pot_rough_1k.jpg` | `1256199fe3a88a0534bcd4c8bf141cfa9a28b68fce3f286193d0713796fd8561` |
| `potted_plant_02` | Potted Plant 02 | Rico Cilliers | [page](https://polyhaven.com/a/potted_plant_02) | `potted_plant_02.bin` | `9c9812482c78a59789ed32fa842b4cbd9365e09c900c31ebb998e5efe627fe97` |
|  |  |  |  | `potted_plant_02_1k.gltf` | `c533dcce0d1aa4379eb7db04601a04983f8df2422b28578de922655a416e64a9` |
|  |  |  |  | `textures/potted_plant_02_leaves_diff_1k.jpg` | `3643dce6e6c0a9f40129bd837ec1a11802e8f43ea43cb29e58219d82e0ac632b` |
|  |  |  |  | `textures/potted_plant_02_leaves_nor_gl_1k.jpg` | `e0fe090ff7a511729c9bbe59df7288b400430fdab178529443dec75e0f06007d` |
|  |  |  |  | `textures/potted_plant_02_leaves_rough_1k.jpg` | `ac8959f70c0e91e77f3cd6fd3f73578b8aed64ac6c33fc34ac027a4e88276960` |
|  |  |  |  | `textures/potted_plant_02_pot_diff_1k.jpg` | `684949bf24821d7e951d46915366b5a388d2e4ccaaa9d5284e718c83604705e9` |
|  |  |  |  | `textures/potted_plant_02_pot_nor_gl_1k.jpg` | `981a68721c8b7b9ac26b96d0210334599d5e8f529362f505082c071a0a58e86c` |
|  |  |  |  | `textures/potted_plant_02_pot_rough_1k.jpg` | `4e92ad8ee0f098050785d9a025e2c5a7d55bc7a7f7e1916cc7627fc7824a938f` |
| `potted_plant_04` | Potted Plant 04 | James Ray Cock | [page](https://polyhaven.com/a/potted_plant_04) | `potted_plant_04.bin` | `158c1d27503d4845eb3573f00c01ae3f4f77f1d6ca8754c67bf1762745946f7f` |
|  |  |  |  | `potted_plant_04_1k.gltf` | `b3a3bc3e97da75844999c4da07b7104b6c023f729a7c045979929b9504184339` |
|  |  |  |  | `textures/potted_plant_04_arm_1k.jpg` | `7f3288345570ef700c851ea382ed267490ffc8c901ccc31f2ec5507e4d098e48` |
|  |  |  |  | `textures/potted_plant_04_diff_1k.jpg` | `8693a971557fbafb12a24a2e23c1a04ab6b04ecdc4d26808c5ad3516a4971f24` |
|  |  |  |  | `textures/potted_plant_04_nor_gl_1k.jpg` | `66e4627f6691a2d8104a6c53a39b41daddbd5bad8103e73f372c39166a3dcb07` |
| `planter_box_01` | Planter Box 01 | James Ray Cock | [page](https://polyhaven.com/a/planter_box_01) | `planter_box_01.bin` | `cc97bc9ee05a90c78e27ca575a83eba86955e863dea8a12826f6ff02c2c11db3` |
|  |  |  |  | `planter_box_01_1k.gltf` | `15c7ff7396d872e5cad6743c796ff0f42e1f3f831fd334a26aa1fdbd11834a1f` |
|  |  |  |  | `textures/planter_box_01_arm_1k.jpg` | `b80b08f88166360af32a076082daaed820f0d364a5bef0acea651485017ccbd6` |
|  |  |  |  | `textures/planter_box_01_diff_1k.jpg` | `5ad77068bf07ca371e18322c04641754a7758f4479e2835b93f671b4a5143bee` |
|  |  |  |  | `textures/planter_box_01_nor_gl_1k.jpg` | `7d2ad01fdfc8ea9e39af0ddc1db710380afad859dc3848302ff72d21a6e21a27` |
| `planter_box_03` | Planter Box 03 | James Ray Cock | [page](https://polyhaven.com/a/planter_box_03) | `planter_box_03.bin` | `ef816549229850ba3015ca8df20c8df6a076c594575d4dc4d952e71e518fd70d` |
|  |  |  |  | `planter_box_03_1k.gltf` | `56a1a36abdfcbdec20e379392c0c3d5d9ba0fff1003cf8f3858fdb58ef9ba9e5` |
|  |  |  |  | `textures/planter_box_03_arm_1k.jpg` | `dcb2eb57ee82838bcd9c65227b2780dbdc1d1f33aa7ec00a198130344334385d` |
|  |  |  |  | `textures/planter_box_03_diff_1k.jpg` | `0cb9ed4e292860bce7f1fcb65820f8292d331d5b654ac09904028c149b5bb4a0` |
|  |  |  |  | `textures/planter_box_03_nor_gl_1k.jpg` | `1c27f3533f68d6680d756e2a02fb01e052219d47a299b86d2c71be8f3443ac68` |
| `dry_branches_medium_01` | Dry Branches Medium 01 | Rico Cilliers | [page](https://polyhaven.com/a/dry_branches_medium_01) | `dry_branches_medium_01.bin` | `969da1e8cbb2d8201e7fa0fc0dac5b19ef354b32c3d8c62dd9faa7cb3833d8ca` |
|  |  |  |  | `dry_branches_medium_01_1k.gltf` | `23f328ded9be1e151ccd7994b303c70221551544c4857a71474c1c01a14b8a22` |
|  |  |  |  | `textures/dry_branches_medium_01_arm_1k.jpg` | `6d1ba6f4763d2815301a15bf62eaf68c345cecafb107e2681d12f26fbc657f5a` |
|  |  |  |  | `textures/dry_branches_medium_01_diff_1k.jpg` | `1fbaf810a9ca29d2faf0a179834e8dce10cf4854bafe13f63af111030b3ec660` |
|  |  |  |  | `textures/dry_branches_medium_01_nor_gl_1k.jpg` | `62f5205bfec599000bb7a430e003bbada939bc8d7976a7d3ab7709fd5893413c` |
| `pachira_aquatica_01` | Pachira Aquatica 01 | Rob Tuytel and Rico Cilliers | [page](https://polyhaven.com/a/pachira_aquatica_01) | `pachira_aquatica_01.bin` | `a803777635a4744cc304bd936806242d8875430cc588295c9fa2792a64747c8e` |
|  |  |  |  | `pachira_aquatica_01_1k.gltf` | `e73b77c0ffadd8b9fa686faabfecf37799123fe4bc756f816145a4f8c9f53364` |
|  |  |  |  | `textures/pachira_aquatica_01_bark_arm_1k.jpg` | `7c44f930e3a6c14acb9043e50d8244da7869f8937233c58276d1b3212a3a6960` |
|  |  |  |  | `textures/pachira_aquatica_01_bark_diff_1k.jpg` | `9ca175a1c105a3555c47626ebead36505c29482ea0018f4c6e9a5828ce6d7b25` |
|  |  |  |  | `textures/pachira_aquatica_01_bark_nor_gl_1k.jpg` | `389b0f8cc3e8bf4ee78ea12c367ff3003d69d8e83de8baf908e6f2e123d1e6a8` |
|  |  |  |  | `textures/pachira_aquatica_01_leaves_arm_1k.jpg` | `42824afde27e7f0111a2e673f0a7cfe0b18bc21d2201b85d9737fce48c1016a3` |
|  |  |  |  | `textures/pachira_aquatica_01_leaves_diff_1k.jpg` | `b3211c240dd2ea7913326e7f21f9db9d029ee487b5e59d58d0e10c8cc77d203f` |
|  |  |  |  | `textures/pachira_aquatica_01_leaves_nor_gl_1k.jpg` | `3a442aa75df0e6f37bb7410f8ae09927b419d2dba202943cda40f52a7194804c` |
| `quiver_tree_01` | Quiver Tree 01 | James Ray Cock, Dario Barresi and Rico Cilliers | [page](https://polyhaven.com/a/quiver_tree_01) | `quiver_tree_01.bin` | `20efdf4aa14825ffd01abb21535afd485a00022c96ad04c1269bb01c137bbe08` |
|  |  |  |  | `quiver_tree_01_1k.gltf` | `aa6885a0fe43b274584851b0947e2209dc64afce1d20a75a1567e790a12d0722` |
|  |  |  |  | `textures/quiver_tree_01_leaf_arm_1k.jpg` | `c0be7dd1b7dcc61fcbe252b2ca656b1ecf7633d9a1bb52cf7006bc97bf6c560c` |
|  |  |  |  | `textures/quiver_tree_01_leaf_diff_1k.jpg` | `5622b466a950b74d296c3d066e0d28d85770232fd5624c5ab0f752de825fae18` |
|  |  |  |  | `textures/quiver_tree_01_leaf_nor_gl_1k.jpg` | `4480bafa755e1886073546aca1fbd6da377c463849f18588c773460c61b4ed0a` |
|  |  |  |  | `textures/quiver_tree_01_trunk_arm_1k.jpg` | `9271edcab1c7224aa6b9e64f0321ae54ad7c074557290cd366c3392e7c330ab7` |
|  |  |  |  | `textures/quiver_tree_01_trunk_diff_1k.jpg` | `47963e7a274bf26da0a49019d01268f5dad9e8a2e6cd17fcd3ba1d2606517f57` |
|  |  |  |  | `textures/quiver_tree_01_trunk_nor_gl_1k.jpg` | `430ccf8d2545f7fe1119433ef34a02111a81f907dfb4ee50654ffdad4b655438` |
| `quiver_tree_02` | Quiver Tree 02 | Dario Barresi and Rico Cilliers | [page](https://polyhaven.com/a/quiver_tree_02) | `quiver_tree_02.bin` | `fd3598b4aea34bc6864452d2dbb37a04e4bfa7ad1ab6062a3b97c485fae258f3` |
|  |  |  |  | `quiver_tree_02_1k.gltf` | `c92ea2f60defaa9c134f43ac606bb7564ade348f92b546ba91c87bc6365d1a56` |
|  |  |  |  | `textures/quiver_tree_02_arm_1k.jpg` | `5d12b154c534503b68766dca96f6486fa0faeb22734b300c58ede695deb2915e` |
|  |  |  |  | `textures/quiver_tree_02_diff_1k.jpg` | `546a745ad765529d3c310178321e145909f4817b06679788ad24d29ec7eae7b7` |
|  |  |  |  | `textures/quiver_tree_02_nor_gl_1k.jpg` | `5073a1d9563331d8a7bc57a36cae9f1d1d69470395be0c460a12c57026b5f1f0` |
| `tree_stump_01` | Tree Stump 01 | Rob Tuytel | [page](https://polyhaven.com/a/tree_stump_01) | `textures/tree_stump_01_arm_1k.jpg` | `d845cd6ab45288c546267d059ebe1f8a737e174330fe9375e5f99e753f2f95d8` |
|  |  |  |  | `textures/tree_stump_01_diff_1k.jpg` | `781ebe420ac4d84f2e44b9e9937a596e3d5d90711d978a1392f8bf3771b5bf31` |
|  |  |  |  | `textures/tree_stump_01_nor_gl_1k.jpg` | `425117514b0386bb6df41cb64a61a624d2596472e05777483d4021b3285e3ceb` |
|  |  |  |  | `tree_stump_01.bin` | `b4d9ca70b3c908c4a638fbd6a23ed96c84055bbbf14cf44b89e31ad59fa21e0a` |
|  |  |  |  | `tree_stump_01_1k.gltf` | `9c66ba87d693f35eb404acaa96e0eeff831c295b61a0a903795584cbcc3527c9` |
| `dead_tree_trunk` | Dead Tree Trunk | Rob Tuytel | [page](https://polyhaven.com/a/dead_tree_trunk) | `dead_tree_trunk.bin` | `c1ac6b3195246e8647a28eee2fbfdd4712a045c7cf2dcb4f5abcc2d40a446ca6` |
|  |  |  |  | `dead_tree_trunk_1k.gltf` | `8baaf1ff66ba1f79acdceed0dc3797a882990a3abb10b18abe56762f34c26e39` |
|  |  |  |  | `textures/dead_tree_trunk_arm_1k.jpg` | `0e0f7d64ac4ee3a7e7861a48f4bbd1ec2c026facd8f48b756f6b5d4557af3fd3` |
|  |  |  |  | `textures/dead_tree_trunk_diff_1k.jpg` | `bc31d7d23db90d90cfb568c583914eeec11b29716b79096818b706a9e3e0216c` |
|  |  |  |  | `textures/dead_tree_trunk_nor_gl_1k.jpg` | `b7c393204c93f0c67535ff3b5d723b26598f9dbb2b5110b74249ab88189f026f` |
| `boulder_01` | Boulder 01 | Rico Cilliers | [page](https://polyhaven.com/a/boulder_01) | `boulder_01.bin` | `7f5b06503d62bd95bfe9c6b8a354a5cc8ff04a4d271a8cf87a3e3125db4232d7` |
|  |  |  |  | `boulder_01_1k.gltf` | `51487934db898b4c24072780a451e34eca5c02e3ada24a62bbc600bbc4019e92` |
|  |  |  |  | `textures/boulder_01_arm_1k.jpg` | `c57187c5746b6be913fa53846cb44ff78743e7ca5000f131c9627b99563c2b87` |
|  |  |  |  | `textures/boulder_01_diff_1k.jpg` | `c38f0e918f6dc16b8d386ba3cdd89805c78320c119a1ceec85856f82b09a65b8` |
|  |  |  |  | `textures/boulder_01_nor_gl_1k.jpg` | `0810cf6e89d89bb6eb065b4d2e2855288f5dcbd2c15c6e40ab90d462021b50aa` |
| `namaqualand_boulder_02` | Namaqualand Boulder 02 | Greg Zaal and Rico Cilliers | [page](https://polyhaven.com/a/namaqualand_boulder_02) | `namaqualand_boulder_02.bin` | `0f6daa7ec9b1a92207c0b09b737ff1eec904aebc1c1eada778afa6e5eacd55c0` |
|  |  |  |  | `namaqualand_boulder_02_1k.gltf` | `3c41b5946cd5b208673ec481a3969047665688b2fab1de99b57a7b4eedde099b` |
|  |  |  |  | `textures/namaqualand_boulder_02_arm_1k.jpg` | `e67643f5de3e2bfdd07fae1137eff0b9d86745a8c60ccac7e64b62e85ae9cee0` |
|  |  |  |  | `textures/namaqualand_boulder_02_diff_1k.jpg` | `e567620fa04906e023e3d3b49860dd32db39b368d72ecfc10ad005945fd4034d` |
|  |  |  |  | `textures/namaqualand_boulder_02_nor_gl_1k.jpg` | `2407a9915ea0cf42b164d42f548618145da892b948327fff67bef6123790a5d7` |
| `rock_moss_set_01` | Rock Moss Set 01 | Kless Gyzen | [page](https://polyhaven.com/a/rock_moss_set_01) | `rock_moss_set_01.bin` | `de8360e6175879aaf02c171911069cf5f1852547f9ca7f10e440085dbcc3315e` |
|  |  |  |  | `rock_moss_set_01_1k.gltf` | `c36675aca9c6b2be7785c2534cf413b03ec82a5a2a5407a2b1c0cdb0346c9727` |
|  |  |  |  | `textures/rock_moss_set_01_diff_1k.jpg` | `40cea65d8aa4ee73a93b04af19963834d061eee9779c3fc2c1cba76eef812ccc` |
|  |  |  |  | `textures/rock_moss_set_01_nor_gl_1k.jpg` | `eb4aad3f207f1dc5b624d74ae240372171626a66912bd71adf7bd3e518181d6e` |
|  |  |  |  | `textures/rock_moss_set_01_rough_1k.jpg` | `4d6ec46623abd8e2cdb855f59c7ce31873ad61b36b60e4de579e9e776a497c6b` |
| `rock_07` | Rock 07 | Jenelle van Heerden | [page](https://polyhaven.com/a/rock_07) | `rock_07.bin` | `e4a532a6d6cf4a08c288f501b790f32cba0528136a29959ce774c3cd39369e7e` |
|  |  |  |  | `rock_07_1k.gltf` | `efcc2dcaa133ff8ad5c865dc2135772e8f5dbc83fa38db2ee2cf25382436b6e6` |
|  |  |  |  | `textures/rock_07_arm_1k.jpg` | `1ed76e9a8542c76bdc6b7b018720ae1f52cd75d9f5ae719f613de3f5032cf4da` |
|  |  |  |  | `textures/rock_07_diff_1k.jpg` | `8ff1965aa1664cc4abcc0131c44ee2b97ab14d6e131d7a51429ff261eeb101c8` |
|  |  |  |  | `textures/rock_07_nor_gl_1k.jpg` | `57cb2210951aeb376164fce5f7c65f03e5599def04873b56cad0f173c275d78d` |
| `rock_09` | Rock 09 | Jenelle van Heerden | [page](https://polyhaven.com/a/rock_09) | `rock_09.bin` | `780c37d6fc11ca3a01c3763535ef883908b6007271a46bd446d2289ded820751` |
|  |  |  |  | `rock_09_1k.gltf` | `636e57eb0090889627da18edaec202ff9f65f83101b94f91b7da4d21dc080ab9` |
|  |  |  |  | `textures/rock_09_arm_1k.jpg` | `594e2cec49e6bb40bd9bab2649e37dcc261079456cf4d6f680f56770c19db5ea` |
|  |  |  |  | `textures/rock_09_diff_1k.jpg` | `afb7ae5ae82238d304aba589391ac6bc87f7cf1dbfe50980c21f762cfdd87efd` |
|  |  |  |  | `textures/rock_09_nor_gl_1k.jpg` | `2195b5c7da3a23af2a5f93dbb20f38bc069028509b106397bc8d2aee0bc55729` |
| `stone_01` | Stone 01 | Dario Barresi and Rico Cilliers | [page](https://polyhaven.com/a/stone_01) | `stone_01.bin` | `ad037d15be3619be6aa3ddb144d450aea43b5efb66b670ba756272bf839418e3` |
|  |  |  |  | `stone_01_1k.gltf` | `e06d59972ef910acde1cc64f9450ddb9c12dcd052031bc9982a7c46e108f6111` |
|  |  |  |  | `textures/stone_01_arm_1k.jpg` | `1cb342823b2883e9885bf7bfe0ed12cd897d2f99a49d3c25b5e2c8f30f38263e` |
|  |  |  |  | `textures/stone_01_diff_1k.jpg` | `c3171a6108bf1b3656b4a3576b329065d7acf6e337506a9e1a15511300c8fc88` |
|  |  |  |  | `textures/stone_01_nor_gl_1k.jpg` | `4d08a934f846913e96152260c824f7d5e642350ede76569ce82d6dc50c45f535` |
| `lambis_shell` | Lambis Shell | Kuutti Siitonen | [page](https://polyhaven.com/a/lambis_shell) | `lambis_shell.bin` | `3129e3a175dbeba8375b21b8f5dec3b559a173f116dc4c402d79afd8751df7aa` |
|  |  |  |  | `lambis_shell_1k.gltf` | `3fbfbe990b12f33af079671bc9ea9b1dd46b50f823692b72aa0d89fe850328e3` |
|  |  |  |  | `textures/lambis_shell_arm_1k.jpg` | `360e5e637404cd8999914ba679d4bcc726b73016b69697631ba7ab33b31b4d2c` |
|  |  |  |  | `textures/lambis_shell_diff_1k.jpg` | `0b9296a51b8a157fff2245fced2a7723db9db4c7ea3e976802e1f9d3f93b7cc8` |
|  |  |  |  | `textures/lambis_shell_nor_gl_1k.jpg` | `285344a5bd1ea5710fdd0447be0fb7b86bd2b5a8d67f1c93d01d4201d8f3e369` |
| `street_rat` | Street Rat | Sean Buckley | [page](https://polyhaven.com/a/street_rat) | `street_rat.bin` | `8b7a6b9bba805537b2009a5e3f7678558edc8a365fb8e5ee2af8dc7ed0bf9f56` |
|  |  |  |  | `street_rat_1k.gltf` | `66d822f0828838a5ffd1f82b846bdf90c962c73781bf8f1da22b487eef6950b2` |
|  |  |  |  | `textures/street_rat_arm_1k.jpg` | `c511beb5d626f9fc9ec02be9d96322d309904f50746146b7ec1188200e7582c2` |
|  |  |  |  | `textures/street_rat_diff_1k.jpg` | `afdbbe2bb1dd7176561c2dce1bf401930e109c5669ad6496384d0fbae24d62a7` |
|  |  |  |  | `textures/street_rat_nor_gl_1k.jpg` | `22b82eb903e46be050c454903879d0ff867b8cbc58f2c3e8c87b52085154f8b9` |
| `food_apple_01` | Food Apple 01 | Oliver Harries | [page](https://polyhaven.com/a/food_apple_01) | `food_apple_01.bin` | `f14ff9647fdd9f5a59ef325f94154e91f1f14cc2563cd3fb572c4fe9ce5756ca` |
|  |  |  |  | `food_apple_01_1k.gltf` | `6a7dc1cda1271c8b08e36e2b9fd44371b7149cca6262c71bc36d971cdac4325f` |
|  |  |  |  | `textures/food_apple_01_diff_1k.jpg` | `b7fc17cfb5013958167bbc089ea4d1c193fb1c61ea4f3c974a9894ed9ba82e8a` |
|  |  |  |  | `textures/food_apple_01_nor_gl_1k.jpg` | `c81b1e51ce7e789b65bfde2f046dcb5ba5773b5c6be3e572313be0600c51721b` |
|  |  |  |  | `textures/food_apple_01_rough_1k.jpg` | `2e5a503af38df7b570b0e81cc9563125f0913b466e01140d4e24ea5ebdbec587` |
| `food_avocado_01` | Food Avocado 01 | Oliver Harries | [page](https://polyhaven.com/a/food_avocado_01) | `food_avocado_01.bin` | `72503b157d307643cc7dc05102d9a8921a091de512c8c42c5a7a1716f99e113f` |
|  |  |  |  | `food_avocado_01_1k.gltf` | `cce51afb7dcdc6c19371806993e2c1096788a10accf453fda1198875e59f7846` |
|  |  |  |  | `textures/food_avocado_01_diff_1k.jpg` | `b6953e91378f491d7aadde14f6dd9e83b22d37b160dcdb944c3f7b35454bae44` |
|  |  |  |  | `textures/food_avocado_01_nor_gl_1k.jpg` | `325b29fb90b621687507eb099993597dd160a43666c2556f0bd717d217902231` |
|  |  |  |  | `textures/food_avocado_01_rough_1k.jpg` | `c830a9276d3069fb0a587d8630b0d8771724279e0e105afb67bf63ab923ca5e0` |
| `food_pomegranate_01` | Food Pomegranate 01 | Oliver Harries | [page](https://polyhaven.com/a/food_pomegranate_01) | `food_pomegranate_01.bin` | `29df7ac780b968c82958f881dba50837811c6d0b428db5099ba3f418969a1951` |
|  |  |  |  | `food_pomegranate_01_1k.gltf` | `75e8bac9feda588189245fe8d145313fe382ee11766101d4b97f1c63476d6698` |
|  |  |  |  | `textures/food_pomegranate_01_diff_1k.jpg` | `b5223d9988b083d850404faf995a23c607ecbcc6ddefed341f67d20fc4a495aa` |
|  |  |  |  | `textures/food_pomegranate_01_nor_gl_1k.jpg` | `1e040ab1af8c27f390eaf70d0dbef973554df31ecac6395375f1aed9d2d64df9` |
|  |  |  |  | `textures/food_pomegranate_01_rough_1k.jpg` | `9d7de886f101623d0d5beec5067734eed455a760445d27fbc7cdf4c7a9704898` |
| `lemon` | Lemon | Kuutti Siitonen | [page](https://polyhaven.com/a/lemon) | `lemon.bin` | `af5a040a7c14cf7d3537ed387ba2d2257feed2dbafb2f922ee566bf01abb859e` |
|  |  |  |  | `lemon_1k.gltf` | `b9cbb0cda757eee2e8f76b9fe9021b0ef208d10a61bae4ac73d5f2c1c20865e3` |
|  |  |  |  | `textures/lemon_arm_1k.jpg` | `35e70eae295a4ce3a2572101740da2db00d28ecfc59d529588ea167b99e58491` |
|  |  |  |  | `textures/lemon_diff_1k.jpg` | `8b77be29d3032852bc6c1e327aefcc83377c405dcd437f85d2aac8b33f921618` |
|  |  |  |  | `textures/lemon_nor_gl_1k.jpg` | `6b82679555281f5addc4b8ba8c89aa0a44163354bb3db906aeec79ff6ce478a4` |
| `bananas` | Bananas | Alexander Shulha | [page](https://polyhaven.com/a/bananas) | `bananas.bin` | `c98b7dbabd8ceb70c9b8ea92611c7c7833dd86c118c8013b941eb379bee26774` |
|  |  |  |  | `bananas_1k.gltf` | `4709a758c91cbfb5df7df23fb6d9ed21778ed0030c260b11f9171ed28659e700` |
|  |  |  |  | `textures/bananas_arm_1k.jpg` | `f5b9a110b75545bec9d80279b02f38c995a257eea5ae5a1f6f6c39e601d4c8a5` |
|  |  |  |  | `textures/bananas_diff_1k.jpg` | `b659aca29f68d038c942cf37f3a89c206c8fea81ff69a5c89d6d7b139bdca6d9` |
|  |  |  |  | `textures/bananas_nor_gl_1k.jpg` | `e760512ee4ed3135d23e7b87c995a4c8ec6a2b7fd767689deb11b6dd1e50e9a5` |
| `sweet_potato` | Sweet Potato | Jan Martens | [page](https://polyhaven.com/a/sweet_potato) | `sweet_potato.bin` | `37608ecca6f9a9c2d25bc166819fb56f2a61076247e732852239662d75295f82` |
|  |  |  |  | `sweet_potato_1k.gltf` | `36a226b95a63b2e22711d75e17818f33f99a17e54737e5469a8c7d2a41896097` |
|  |  |  |  | `textures/sweet_potato_arm_1k.jpg` | `74e4d5b33dd0ffa0217a3c65e99e7464d72b16d2c00aafe88d837dd606a6a37a` |
|  |  |  |  | `textures/sweet_potato_diff_1k.jpg` | `f236b36b78fd82fa6861c7e256435885bb72c4f4d7c8137989061cdda14a3d69` |
|  |  |  |  | `textures/sweet_potato_nor_gl_1k.jpg` | `58e724f0cd776b898ab479f49edfae441b5f97d02a4941112f91106898135140` |
| `yellow_onion` | Yellow Onion | Kuutti Siitonen | [page](https://polyhaven.com/a/yellow_onion) | `textures/yellow_onion_arm_1k.jpg` | `77398ea7072602555a86510bfe37a7427a22932efc13de799c6fe2bbe62d2b8d` |
|  |  |  |  | `textures/yellow_onion_diff_1k.jpg` | `ad28b9926c9190398f1006fcf0b89c44255eb41aee5d52391a41ad5fc0f13e80` |
|  |  |  |  | `textures/yellow_onion_nor_gl_1k.jpg` | `f471dbeb82baaf3d743f28a254ed94587f83bd6131f03e656655c6d48717f137` |
|  |  |  |  | `yellow_onion.bin` | `586c1e459e31e0647d090df4497e88c4e905e598607e9632590fb74cce7ef5f5` |
|  |  |  |  | `yellow_onion_1k.gltf` | `0d4aaa4046c5b471ea7f9197c453f3d48699bc85e06fd13606c8ea09a1dce699` |
| `moon_rock_01` | Moon Rock 01 | Greg Zaal, Rico Cilliers, Jenelle van Heerden and Dario Barresi | [page](https://polyhaven.com/a/moon_rock_01) | `moon_rock_01.bin` | `c6671327046efd27ab1a97c4c716412f209a063184e65f0376e3be6583e8f52a` |
|  |  |  |  | `moon_rock_01_1k.gltf` | `004cc353fa0c29572a9ba40535f3716c297466fdf2c650d36deaf9e27eed5ce7` |
|  |  |  |  | `textures/moon_rock_01_arm_1k.jpg` | `168cbef24f61a6602068d634f858a297bfa7b3675a43be6230e0daf2e8953cf9` |
|  |  |  |  | `textures/moon_rock_01_diff_1k.jpg` | `1cdcb7dea183431326751abc03d30f89f1c51e99ce5b851401d51bd38f606c0b` |
|  |  |  |  | `textures/moon_rock_01_nor_gl_1k.jpg` | `0b58d5009e7b317698eaff224bcf01c912c11ffc52203a728940e5e46a7494e9` |
| `moon_rock_02` | Moon Rock 02 | Rico Cilliers, Greg Zaal and Jenelle van Heerden | [page](https://polyhaven.com/a/moon_rock_02) | `moon_rock_02.bin` | `3ba6af10eebb46347e4e0c9d3e2a836d1328525d9d47e82b798a13d9ca2b216f` |
|  |  |  |  | `moon_rock_02_1k.gltf` | `fada2419ab6de440c24081bf06545f37c41c3d4f8bb57fc4d1ba45bdb35baf5d` |
|  |  |  |  | `textures/moon_rock_02_arm_1k.jpg` | `4b87eaca9c57ecb145b26033cfb9fbb03191b67777458e4e699eaca823cca0e2` |
|  |  |  |  | `textures/moon_rock_02_diff_1k.jpg` | `2df7bedcd0f169d76f37af52768c2a674019b6c6b812492a47c230726cff96ad` |
|  |  |  |  | `textures/moon_rock_02_nor_gl_1k.jpg` | `6c7a4c51e89ee1b66b243a8341e8491bcc5a9151c30feee5b35e19742106f872` |
| `moon_rock_03` | Moon Rock 03 | Greg Zaal, Rico Cilliers and Jenelle van Heerden | [page](https://polyhaven.com/a/moon_rock_03) | `moon_rock_03.bin` | `b9e79d1c12719515f48b8e27ddf692f9e2076ad4eafd1cf4a4d12d1bcc6d85df` |
|  |  |  |  | `moon_rock_03_1k.gltf` | `aee7860497473cba4d06038abaa37e6da675cc97a4e7fa2fdee28ebf8844eea1` |
|  |  |  |  | `textures/moon_rock_03_arm_1k.jpg` | `748403657a81b7c38c2cf8ddce22d8f41212a33a41520a92df79ba31c9b229dc` |
|  |  |  |  | `textures/moon_rock_03_diff_1k.jpg` | `ab94cec085c5e6c5db832f7c69c504bfefcffce0a0c2215f592ebcbbaa12862b` |
|  |  |  |  | `textures/moon_rock_03_nor_gl_1k.jpg` | `b5ace21b213a3c76ba6e0fabd37a9150ef4b525214fb5eba17546ec480f14bf7` |
| `moon_rock_04` | Moon Rock 04 | Greg Zaal, Rico Cilliers and Jenelle van Heerden | [page](https://polyhaven.com/a/moon_rock_04) | `moon_rock_04.bin` | `561664fd5fcac47a00012f050af4e427c8357f156497189f063d67e38a64ce5e` |
|  |  |  |  | `moon_rock_04_1k.gltf` | `09f7f305fd3e3711a4d52712bdb2e935cfcf669c30965827f089b57d81930d0f` |
|  |  |  |  | `textures/moon_rock_04_arm_1k.jpg` | `9b0f994f4e0a8b815a6fa017a07ec4e7b4bb1dfa66fee9851a1fe11ec22f966b` |
|  |  |  |  | `textures/moon_rock_04_diff_1k.jpg` | `4d94c93aa585555d7aedc579b7bdd160a38b5ee47ef96a1e6c20a9134aaee2ba` |
|  |  |  |  | `textures/moon_rock_04_nor_gl_1k.jpg` | `a62082b898900550d273a9af0207ed7bf3d1fcb2e742a21361216af5e2e86bf3` |
| `moon_rock_05` | Moon Rock 05 | Greg Zaal, Rico Cilliers and Jenelle van Heerden | [page](https://polyhaven.com/a/moon_rock_05) | `moon_rock_05.bin` | `15fd7e9cc1a2636c432a5f7cf3112dcf60bca059068db0f18e212e693c7af07e` |
|  |  |  |  | `moon_rock_05_1k.gltf` | `f41052a54dd51d6c4e7c0b26556ea80798cf566bd9797c7c0529960b86cc0be2` |
|  |  |  |  | `textures/moon_rock_05_arm_1k.jpg` | `7697d7612515f5f96aae196d769e44d458084afcfd91a260379a877d06ec5dc3` |
|  |  |  |  | `textures/moon_rock_05_diff_1k.jpg` | `0be388345c96c3f0da59ba69cac23a4579a7804e34e46f6a9f130b73db45a216` |
|  |  |  |  | `textures/moon_rock_05_nor_gl_1k.jpg` | `6b0b85bbade95df9ecfd2f5fb1576a3da8c98824a1c1ceea7ce2c48f6068a1d6` |
| `moon_rock_06` | Moon Rock 06 | Greg Zaal, Jenelle van Heerden and Rico Cilliers | [page](https://polyhaven.com/a/moon_rock_06) | `moon_rock_06.bin` | `41885795c796e492cc8158fe8ada1ac2cf0d0b91cbcb9bf6f473b81cabfd7418` |
|  |  |  |  | `moon_rock_06_1k.gltf` | `8761f36dc8a800d326dcabb826a15b39d07aa8f3663ef4b591c79f8d2016e320` |
|  |  |  |  | `textures/moon_rock_06_arm_1k.jpg` | `1955fd2613d0e2d0a7edffa6f5ce1d25eec8394f7ed484a3daaa46d3a29dc6f3` |
|  |  |  |  | `textures/moon_rock_06_diff_1k.jpg` | `2b70037d05ee05df98893d60adf4e63795a5e5922b4562ff03c3fb659e3b9498` |
|  |  |  |  | `textures/moon_rock_06_nor_gl_1k.jpg` | `bc5c052a09b6a79a897a5d0021fe478be19170c76802aa0b315d3dbba8a10f73` |
| `moon_rock_07` | Moon Rock 07 | Greg Zaal, Rico Cilliers and Jenelle van Heerden | [page](https://polyhaven.com/a/moon_rock_07) | `moon_rock_07.bin` | `86d82068bc2d7f65cf653e9e591cd14b40e3ef893924dba46a8c9747269f1e14` |
|  |  |  |  | `moon_rock_07_1k.gltf` | `5aec6881f1c76cfd57a9c58c356bf2bf69c5acb80705246fc5df63dde9fc906e` |
|  |  |  |  | `textures/moon_rock_07_arm_1k.jpg` | `b3e39d8b88a181960c6b950c9f7642addbec3793aeda319e577d5154d9ec4be3` |
|  |  |  |  | `textures/moon_rock_07_diff_1k.jpg` | `ea0228898a9ee7cbca4392aa385d5998f6769adcc70b3d778ccde4b944029617` |
|  |  |  |  | `textures/moon_rock_07_nor_gl_1k.jpg` | `c5c40bd39c605ac2128bfa17d869868c73dad9af830fcda5be0f84ea83cebea6` |
| `dining_chair_02` | Dining Chair 02 | James Ray Cock | [page](https://polyhaven.com/a/dining_chair_02) | `dining_chair_02.bin` | `c7f1ef858f73815176d2ab304472a69ccf6097e971e5258eb924a75f841d4af5` |
|  |  |  |  | `dining_chair_02_1k.gltf` | `88352a44a17319846f61fe03ce75c79fb1849aa508b6a262366c149c1bbd06b8` |
|  |  |  |  | `textures/dining_chair_02_arm_1k.jpg` | `0a81c0c886baa1e65d94fb6fb90ab4751bee319888ecf1c428ae62042d8a5b15` |
|  |  |  |  | `textures/dining_chair_02_diff_1k.jpg` | `343990f764790da1149485a422dee2bc6797945a6af06a37d02d7a7de041acf5` |
|  |  |  |  | `textures/dining_chair_02_nor_gl_1k.jpg` | `348703512ca1215f8389e9108419c2d1a46537663db25f423c3ef900d20cfe61` |
| `painted_wooden_chair_01` | Painted Wooden Chair 01 | Kuutti Siitonen | [page](https://polyhaven.com/a/painted_wooden_chair_01) | `painted_wooden_chair_01.bin` | `eaf952048db1e770c45898049b8abe28deb83d3dbbaad81d5e7e43e22a322295` |
|  |  |  |  | `painted_wooden_chair_01_1k.gltf` | `34f55ebe1851b89c045dc62d4461c848de3b93c0668e752a2b5f6cbed2d91a5e` |
|  |  |  |  | `textures/painted_wooden_chair_01_arm_1k.jpg` | `9d2de0ea0d630e8e5af05424b1f41b1ae4a80465d27a78eb471cd7f8556db84e` |
|  |  |  |  | `textures/painted_wooden_chair_01_diff_1k.jpg` | `de67d1f8a0318616a7ee769cbe5c513301c2b25056542d011bb4359498f9e25d` |
|  |  |  |  | `textures/painted_wooden_chair_01_nor_gl_1k.jpg` | `27301c3ac6a7daf9e0ba418ec85feaa44cc898e61d048211bca57133f22e1807` |
| `modern_arm_chair_01` | Modern Arm Chair 01 | Vibrant Nordic | [page](https://polyhaven.com/a/modern_arm_chair_01) | `modern_arm_chair_01.bin` | `8755f2f498c0bb165660379d1b045465751c16bbeaf553c8dd76bb14c16d1ff6` |
|  |  |  |  | `modern_arm_chair_01_1k.gltf` | `d31be520add2603447b43acedbdacf9516866f7c89e9ea9230c9edbac9cc6e6a` |
|  |  |  |  | `textures/modern_arm_chair_01_legs_arm_1k.jpg` | `c76b65200a52cf649a865baf7f879dc34277b923edaac7ec8164eaf7c51c935d` |
|  |  |  |  | `textures/modern_arm_chair_01_legs_diff_1k.jpg` | `6291421a8db6cd9bbbc8c141aa087465d698427249f813d24c6e5ccdbf0bf536` |
|  |  |  |  | `textures/modern_arm_chair_01_legs_nor_gl_1k.jpg` | `af328e8530884907cf0d38a675338bb4e2b03c56ed2d21eb5abf505bb67c11de` |
|  |  |  |  | `textures/modern_arm_chair_01_pillow_arm_1k.jpg` | `fec333290ddfd70e78428251874d30d5410d6d0a956dd84922b0d3f3596e4b7a` |
|  |  |  |  | `textures/modern_arm_chair_01_pillow_diff_1k.jpg` | `f1935436b460ad5c03ac7ff9d1e1b4aaedcdc9a503d79c257beb8cdac2e9e1f7` |
|  |  |  |  | `textures/modern_arm_chair_01_pillow_nor_gl_1k.jpg` | `2717b9d22e1d3533e3c7436a0230b00b1d25bf396246679825c8db08edaba0a8` |
| `mid_century_lounge_chair` | Mid Century Lounge Chair | Kuutti Siitonen | [page](https://polyhaven.com/a/mid_century_lounge_chair) | `mid_century_lounge_chair.bin` | `26346cdc548ad74b1b6db5734c8c231c3c740656b012de2cc3bbc2b3b975200c` |
|  |  |  |  | `mid_century_lounge_chair_1k.gltf` | `47c5769ee4dfa350e2506a6a76d8ef58a1e1060344acda35c503ddff46645d26` |
|  |  |  |  | `textures/mid_century_lounge_chair_arm_1k.jpg` | `9fa5fa4af5306576a3a27886767feec5431f41d94df9119f2ccced8f0b024f1a` |
|  |  |  |  | `textures/mid_century_lounge_chair_diff_1k.jpg` | `ae1f80e964426b49f70b402403c444a655bdaa363d8d43fee5b57fcb3b492c54` |
|  |  |  |  | `textures/mid_century_lounge_chair_nor_gl_1k.jpg` | `4bb4b325e4478f5d9063e4e061cf34bc6ccc3067abda608c1548c4a367f50397` |
| `vintage_grandfather_clock_01` | Vintage Grandfather Clock 01 | Yann Kervran and James Ray Cock | [page](https://polyhaven.com/a/vintage_grandfather_clock_01) | `textures/vintage_grandfather_clock_01_arm_1k.jpg` | `e0425b70773bc624f296f3b83f3a8001ac05f3d2cbcd1b1e1bd79dd1ca4b94de` |
|  |  |  |  | `textures/vintage_grandfather_clock_01_diff_1k.jpg` | `2da73ab925dd5c18aa4c428f34519919a115dc45c37cf27976a3a15323ef7d9f` |
|  |  |  |  | `textures/vintage_grandfather_clock_01_nor_gl_1k.jpg` | `a41aff853e19918f81c6b3d2a4b14034ca002b136779f8e5daa10d33cbdbecf7` |
|  |  |  |  | `vintage_grandfather_clock_01.bin` | `a6369fa664dd13d281e87c63f0ba31a0350291c93322fd10ec63f2ba4d252fd3` |
|  |  |  |  | `vintage_grandfather_clock_01_1k.gltf` | `5d3aa1d5daabe830aed603e448a8f14f3993ec8a1116e083c181420a4fe1573a` |
|  |  |  |  | `vintage_grandfather_clock_01_no_glass.gltf` | `45cdce08afaa3f393515b85189faa8a1ff32ac7983633d0884f8401796c3aa67` |
| `boombox` | Boombox | Thomas Paul Mouilleron | [page](https://polyhaven.com/a/boombox) | `boombox.bin` | `2579a18ff22b3c3466cd557ce3e4bbe517091bb7158172bdf9371ca993f9c49f` |
|  |  |  |  | `boombox_1k.gltf` | `8f5851b81d0d0b16fadf9ca89133b59ee48718ed8d9f8244b87e4d293755d2d3` |
|  |  |  |  | `textures/boombox_arm_1k.jpg` | `8fa0c9a71c2606a9acea192763adc733298267243a3abae75c75a2477f42cbf6` |
|  |  |  |  | `textures/boombox_diff_1k.jpg` | `8ad03125524ecc218810f2b100dc047958184b3e98c6c2d89854fd7ec88be981` |
|  |  |  |  | `textures/boombox_nor_gl_1k.jpg` | `684211254308ea8c8235852dc93b5c22dc80f62f2acfa83f71cf083076ab00cd` |
|  |  |  |  | `textures/boombox_speakers_arm_1k.jpg` | `00d7de33b77f5c8f7386679dfcc9daad3f5ca124ced0021f641ecb6739364443` |
|  |  |  |  | `textures/boombox_speakers_diff_1k.jpg` | `4240a5bbbed85dab19e10c753aa6022a9d5e8d3d1c3ff05620b8e62459dcd1b3` |
| `vintage_microwave` | Vintage Microwave | Adam Nekola | [page](https://polyhaven.com/a/vintage_microwave) | `textures/vintage_microwave_arm_1k.jpg` | `740abbcdda87c94e5bc2f40e3c9e8f7798e4ca6ca44ecd70f20c2c5b503f1ee0` |
|  |  |  |  | `textures/vintage_microwave_diff_1k.jpg` | `09a23468f70a41b16a3ae97b53940ff4178f5466a6e3a4ad4dfea416ed6691de` |
|  |  |  |  | `textures/vintage_microwave_nor_gl_1k.jpg` | `9fd35346f2a6afa85d07c0904a3a8337dababb7347ee3c207e9243303e437b8c` |
|  |  |  |  | `vintage_microwave.bin` | `f09ab1eb99ca23e7a3496ead7372de9281018c11ae5b2e9eb50f1d06f2bfe4a3` |
|  |  |  |  | `vintage_microwave_1k.gltf` | `d44f101ca3826e4ae4976bc4de96f31f15ea00f95775e41dc1eaf54aa598c8e0` |
| `cardboard_box_01` | Cardboard Box 01 | Rahul Chaudhary | [page](https://polyhaven.com/a/cardboard_box_01) | `cardboard_box_01.bin` | `7212d43b4cb56459e46d31ab34dc7c310fcfbe170f4a588416dea07ae5628a4b` |
|  |  |  |  | `cardboard_box_01_1k.gltf` | `6038bcc5bba5a08a5f6643a265977e37e3d14553e62981e144c33a89f10b78e1` |
|  |  |  |  | `textures/cardboard_box_01_arm_1k.jpg` | `5db63828d0f904c6a8d9c83afc912260b2a27261c15a28d06360519384574d2b` |
|  |  |  |  | `textures/cardboard_box_01_diff_1k.jpg` | `122c7ba8c5935e289804a730b480677a4bffdf74a45c91970cba682df92e171c` |
|  |  |  |  | `textures/cardboard_box_01_nor_gl_1k.jpg` | `d2d1f529a851966b65411b5094510dd9eba03cd5c0a89921f79325c377a8e8eb` |
| `garden_gnome` | Garden Gnome | Bhargav Kubal | [page](https://polyhaven.com/a/garden_gnome) | `garden_gnome.bin` | `d3b29486e4c7ad51ce564524e5e2b1c80afeef1b85ea4027a98ec3deca934b1d` |
|  |  |  |  | `garden_gnome_1k.gltf` | `613f28205e58f4a1c2a638e2bbef41873a7c25d11aa30c2fe53e7ed941e4403e` |
|  |  |  |  | `textures/garden_gnome_arm_1k.jpg` | `6dab7c92e9beccada880a069c5ebd8024652dff2c298f25ff0d066dac0e931bb` |
|  |  |  |  | `textures/garden_gnome_diff_1k.jpg` | `83b80ce2bcdbba447886d87c0b7e386d7bde481b0874ecb6ddae703a2b19409d` |
|  |  |  |  | `textures/garden_gnome_nor_gl_1k.jpg` | `b307397872a096621117e12dc28c4543a7021e6f01d3f341cf3b2346bc68ec89` |
| `metal_trash_can` | Metal Trash Can | GurJas Studios | [page](https://polyhaven.com/a/metal_trash_can) | `metal_trash_can.bin` | `a9b9f526b655bef865933335f2cfc8c8f0bd1a35fda05b290a93e3061f2b6c8a` |
|  |  |  |  | `metal_trash_can_1k.gltf` | `ccdc55ecfe43db2174c9257891e92551882a874564bb9a7908cafc5268b46c0c` |
|  |  |  |  | `textures/metal_trash_can_arm_1k.jpg` | `b23dcdb2ed40c1c6cfbd2d2779c6f075025b7269bfbbed2a70c6bdb7167e47fb` |
|  |  |  |  | `textures/metal_trash_can_diff_1k.jpg` | `920c895a31b1cd2c000123c0592c70c33d46562752987da98070e7e0eebb662f` |
|  |  |  |  | `textures/metal_trash_can_nor_gl_1k.jpg` | `b977f17aa9d4718ffc91a62868b7171b4479578b8cffd1d32001d92552af81a4` |
|  |  |  |  | `textures/metal_trash_can_rust_arm_1k.jpg` | `31a6269e98a3a8b2a2d6db8f58724e0151d5312b5137e6d59b5a2ba873989159` |
|  |  |  |  | `textures/metal_trash_can_rust_diff_1k.jpg` | `51c44248305b111d978f7e0cbfe4a71ab7f49549968ce37c54b635d74c2cfba1` |
|  |  |  |  | `textures/metal_trash_can_rust_nor_gl_1k.jpg` | `a5497588e00e5e56db72e701457fc8a46d3a1fa7d9dd7bf9d79e02cada09e84b` |

The seven moon rocks (scans of Apollo samples, CC0) were added on 21 November 2026 for space, the same way.
