# TFT BIN Schema Reference — Flint
# Generated: 2026-11-28T17:30:44.215833300+00:00
# WADs: 2 | TFT BINs parsed: 2450 | Failed: 0
# Classes: 484 | Fields: 2198
# Up to 3 sample entries per root class, polymorphic lists collect distinct concrete subclasses.
#
# Source: Companions.wad.client + Maps/Shipping/Map22*.wad.client
# Format: real ritobin block syntax — copy any block straight into a .ritobin file.

#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {
    "DATA/Characters/TFT_GoldMine/TFT_GoldMine.bin"
    "DATA/Characters/TFT_GoldMine/Animations/Skin13.bin"
    "DATA/Characters/TFT_Set10Carousel_Props/Animations/Skin8.bin"
    "DATA/Characters/TFT_Set10Carousel_Props/TFT_Set10Carousel_Props.bin"
    "DATA/Characters/TFT4_LunarRevel_Boat/TFT4_LunarRevel_Boat.bin"
    "DATA/Characters/TFT4_LunarRevel_Boat/Animations/Skin0.bin"
    "DATA/Characters/TFT4_LunarRevel_Boat/TFT4_LunarRevel_Boat_Multi_Skins_Root_Skins_Skin0_Skins_Skin1_Skins_Skin2_Skins_Skin3_Skins_Skin4_Skins_Skin5_Skins_Skin6_Skins_Skin7.bin"
    "DATA/Characters/TFT4_LunarRevel_Boat/TFT4_LunarRevel_Boat_Multi_Skins_Root_Skins_Skin0.bin"
}
entries: map[hash,embed] = {
    "Characters/TFT4_Nexus_Golem/CharacterRecords/Root" = CharacterRecord {
        mCharacterName: string = "TFT4_Nexus_Golem"
        primaryAbilityResource: embed = AbilityResourceSlotInfo {
            arAllowMaxValueToBeOverridden: bool = true
            arType: u8 = 0
            0x726ee5cd: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0xc4ab3550: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0x452033bb: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
        }
        friendlyTooltip: string = "game_character_friendlyTooltip_Blue_Minion_MechMelee"
        enemyTooltip: string = "game_character_enemyTooltip_Blue_Minion_MechMelee"
        name: string = "game_character_displayname_Blue_NexusMinion"
        useRiotRelationships: bool = true
        flags: u32 = 8398280
        baseHPModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        hpPerLevelModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseStaticHPRegenModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        0x2290fc9a: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseDamageModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        damagePerLevelModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseArmorModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseMoveSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        basicAttack: embed = AttackSlotData {
            mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
            mAttackDelayCastOffsetPercent: option[f32] = 0.0595
            mAttackProbability: option[f32] = 0.5
        }
        expGivenOnDeath: f32 = 77
        goldGivenOnDeath: f32 = 22
        selectionHeight: f32 = 68
        selectionRadius: f32 = 52
        pathfindingCollisionRadius: f32 = 35.36
        characterToolData: embed = characterToolData {
            description: string = "game_character_description_Poro"
            Sound: embed = ToolSoundData {
                Death: string = "Skeleton_Minion_Archer_Death.wav"
            }
            mapAIPresence: map[u32,embed] = {
                0 = ToolAiPresence {}
            }
            baseAttackSpeedBonus: f32 = 60
            AttackSpeed: f32 = 1.6
            classification: string = "Arcane"
            championId: i32 = 891
        }
        healthBarHeight: f32 = 180
        healthBarFullParallax: bool = true
        attackSpeedRatioModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        perceptionBubbleRadius: option[f32] = 900
        significance: f32 = 0.3
        minimapIconOverride: string = "Ward"
        overrideGameplayCollisionRadius: option[f32] = 1
        unitTagsString: string = "Ward | Special | Special_TurretIgnores | Special_UntargetableBySpells"
        recordAsWard: bool = true
        CritDamageMultiplier: f32 = 2
        mFallbackCharacterName: string = "SightWard"
        DisguiseMinimapIconOverride: string = "Ward"
        weaponMaterials: list[string] = { "GiantWolfBasicAttack" }
        Script: link = 0x2dddf158
    }
    "Characters/TFT_Generic_Interaction/CharacterRecords/Root" = CharacterRecord {
        mCharacterName: string = "TFT4_Nexus_Golem"
        primaryAbilityResource: embed = AbilityResourceSlotInfo {
            arAllowMaxValueToBeOverridden: bool = true
            arType: u8 = 0
            0x726ee5cd: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0xc4ab3550: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0x452033bb: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
        }
        friendlyTooltip: string = "game_character_friendlyTooltip_Blue_Minion_MechMelee"
        enemyTooltip: string = "game_character_enemyTooltip_Blue_Minion_MechMelee"
        name: string = "game_character_displayname_Blue_NexusMinion"
        useRiotRelationships: bool = true
        flags: u32 = 8398280
        baseHPModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        hpPerLevelModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseStaticHPRegenModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        0x2290fc9a: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseDamageModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        damagePerLevelModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseArmorModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseMoveSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        basicAttack: embed = AttackSlotData {
            mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
            mAttackDelayCastOffsetPercent: option[f32] = 0.0595
            mAttackProbability: option[f32] = 0.5
        }
        expGivenOnDeath: f32 = 77
        goldGivenOnDeath: f32 = 22
        selectionHeight: f32 = 68
        selectionRadius: f32 = 52
        pathfindingCollisionRadius: f32 = 35.36
        characterToolData: embed = characterToolData {
            description: string = "game_character_description_Poro"
            Sound: embed = ToolSoundData {
                Death: string = "Skeleton_Minion_Archer_Death.wav"
            }
            mapAIPresence: map[u32,embed] = {
                0 = ToolAiPresence {}
            }
            baseAttackSpeedBonus: f32 = 60
            AttackSpeed: f32 = 1.6
            classification: string = "Arcane"
            championId: i32 = 891
        }
        healthBarHeight: f32 = 180
        healthBarFullParallax: bool = true
        attackSpeedRatioModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        perceptionBubbleRadius: option[f32] = 900
        significance: f32 = 0.3
        minimapIconOverride: string = "Ward"
        overrideGameplayCollisionRadius: option[f32] = 1
        unitTagsString: string = "Ward | Special | Special_TurretIgnores | Special_UntargetableBySpells"
        recordAsWard: bool = true
        CritDamageMultiplier: f32 = 2
        mFallbackCharacterName: string = "SightWard"
        DisguiseMinimapIconOverride: string = "Ward"
        weaponMaterials: list[string] = { "GiantWolfBasicAttack" }
        Script: link = 0x2dddf158
    }
    "Characters/TFT5_Lair_Motorcycle/CharacterRecords/Root" = CharacterRecord {
        mCharacterName: string = "TFT4_Nexus_Golem"
        primaryAbilityResource: embed = AbilityResourceSlotInfo {
            arAllowMaxValueToBeOverridden: bool = true
            arType: u8 = 0
            0x726ee5cd: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0xc4ab3550: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0x452033bb: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
        }
        friendlyTooltip: string = "game_character_friendlyTooltip_Blue_Minion_MechMelee"
        enemyTooltip: string = "game_character_enemyTooltip_Blue_Minion_MechMelee"
        name: string = "game_character_displayname_Blue_NexusMinion"
        useRiotRelationships: bool = true
        flags: u32 = 8398280
        baseHPModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        hpPerLevelModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseStaticHPRegenModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        0x2290fc9a: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseDamageModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        damagePerLevelModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseArmorModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseMoveSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        basicAttack: embed = AttackSlotData {
            mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
            mAttackDelayCastOffsetPercent: option[f32] = 0.0595
            mAttackProbability: option[f32] = 0.5
        }
        expGivenOnDeath: f32 = 77
        goldGivenOnDeath: f32 = 22
        selectionHeight: f32 = 68
        selectionRadius: f32 = 52
        pathfindingCollisionRadius: f32 = 35.36
        characterToolData: embed = characterToolData {
            description: string = "game_character_description_Poro"
            Sound: embed = ToolSoundData {
                Death: string = "Skeleton_Minion_Archer_Death.wav"
            }
            mapAIPresence: map[u32,embed] = {
                0 = ToolAiPresence {}
            }
            baseAttackSpeedBonus: f32 = 60
            AttackSpeed: f32 = 1.6
            classification: string = "Arcane"
            championId: i32 = 891
        }
        healthBarHeight: f32 = 180
        healthBarFullParallax: bool = true
        attackSpeedRatioModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        perceptionBubbleRadius: option[f32] = 900
        significance: f32 = 0.3
        minimapIconOverride: string = "Ward"
        overrideGameplayCollisionRadius: option[f32] = 1
        unitTagsString: string = "Ward | Special | Special_TurretIgnores | Special_UntargetableBySpells"
        recordAsWard: bool = true
        CritDamageMultiplier: f32 = 2
        mFallbackCharacterName: string = "SightWard"
        DisguiseMinimapIconOverride: string = "Ward"
        weaponMaterials: list[string] = { "GiantWolfBasicAttack" }
        Script: link = 0x2dddf158
    }
    "Characters/TFT4_Nexus_Golem/Skins/Meta" = SkinCharacterMetaDataProperties {
        relativeColorSwapTable: list[i32] = { 1, 0 }
    }
    "Characters/TFT_BattleStadium_Props/Skins/Meta" = SkinCharacterMetaDataProperties {
        relativeColorSwapTable: list[i32] = { 1, 0 }
    }
    "Characters/TFT_EnchantedForest_Props/Skins/Meta" = SkinCharacterMetaDataProperties {
        relativeColorSwapTable: list[i32] = { 1, 0 }
    }
    "Characters/TFT_GoldMine/Skins/Skin13" = SkinCharacterDataProperties {
        championSkinName: string = "TFT_GoldMine_LunarRevel_City"
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/TFT_GoldMine/Animations/Skin13"
        }
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skl"
            simpleSkin: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skn"
            texture: file = 0x43537bd0f3b684e6
            SkinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            castShadows: bool = false
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            Material: link = "Characters/TFT4_LunarRevel_Boat/Skins/Skin0/Materials/Diffuse_Alpha_inst"
            boundingCylinderRadius: f32 = 300
            boundingCylinderHeight: f32 = 300
            initialSubmeshToHide: string = "Hologram_Temp_A_MAT"
            materialOverride: list[embed] = {
                SkinMeshDataProperties_MaterialOverride {
                    Material: link = "Characters/TFT_Choncc_Props/Skins/Skin3/Materials/ArtToys_Red_Mat"
                    Submesh: string = "ArtToys_Body"
                    texture: file = 0x3e2aa79fc292a36f
                }
            }
            submeshRenderOrder: string = "Home Face_A Face_B Face_C Face_D"
            overrideBoundingBox: option[vec3] = { 2000, 200, 2000 }
            EmitterSubmeshAvatarToHide: string = "Eyes Mouth"
            initialSubmeshShadowsToHide: string = "Phiz_A Baby Scissors Phiz_B Needles_A Baguette_A CakeA Omelerice Smears Needles_B Needles_D Needles_C Ribbon"
            rigPoseModifierData: list[pointer] = {
                ConformToPathRigPoseModifierData {
                    mStartingJointName: hash = "tail1"
                    mEndingJointName: hash = "tail4"
                    mDefaultMaskName: hash = 0x7136e1bc
                    mMaxBoneAngle: f32 = 45
                    mDampingValue: f32 = 30
                    mVelMultiplier: f32 = -0.25
                }
            }
            fresnelColor: rgba = { 17, 150, 2, 255 }
            ReducedBoneSkinning: bool = true
            InitialSubmeshAvatarToHide: string = "Eye_A Eye_B Screen_B"
            materialController: pointer = 0xeaf8e31e {}
            brushAlphaOverride: f32 = 0.6
        }
        idleParticlesEffects: list[embed] = {
            SkinCharacterDataProperties_CharacterIdleEffect {
                effectKey: hash = 0xab656bba
                boneName: string = "Root"
                Position: vec3 = { 0, 10, -300 }
                targetBoneName: string = "Hat_End"
                effectName: string = "TFT_Jinx_GoldMine_Idle"
            }
        }
        mResourceResolver: link = "Characters/TFT_GoldMine/Skins/Skin13/Resources"
        objectPath: hash = "Characters/TFT_GoldMine/Skins/Skin13"
        armorMaterial: string = "Metal"
        emoteBuffbone: string = ""
        godrayFXbone: string = ""
        championSkinId: i32 = 170
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = { "SightWardSkin140", "TFT_GoldMine", "TFT_GoldMineSkin02" }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "SightWard_Skin140"
                    bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                    Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                    voiceOver: bool = true
                }
            }
        }
        iconCircle: option[file] = 0xa38f62d49a9d3282
        iconSquare: option[file] = 0xa38f62d49a9d3282
        healthBarData: embed = CharacterHealthBarDataRecord {
            hpPerTick: f32 = 1
            unitHealthBarStyle: u8 = 15
            showWhileUntargetable: bool = true
            AlphaOutWhileUntargetable: bool = false
        }
        mAdditionalResourceResolvers: list[link] = { "Characters/TFT7_Nursery_BabyDragon/Skins/Skin0/Resources", "Characters/TFT7_Nursery_BabyDragon/Skins/Skin1/Resources", "Characters/TFT7_Nursery_BabyDragon/Skins/Skin2/Resources" }
        metaDataTags: string = "skinline:skt"
        emoteLoadout: hash = 0xfae7947f
        defaultAnimations: list[string] = { "Buffbones", "" }
        skinClassification: u32 = 2
        skinParent: i32 = 93
    }
    "Characters/TFT_Set10Carousel_Props/Skins/Skin8" = SkinCharacterDataProperties {
        championSkinName: string = "TFT_GoldMine_LunarRevel_City"
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/TFT_GoldMine/Animations/Skin13"
        }
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skl"
            simpleSkin: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skn"
            texture: file = 0x43537bd0f3b684e6
            SkinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            castShadows: bool = false
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            Material: link = "Characters/TFT4_LunarRevel_Boat/Skins/Skin0/Materials/Diffuse_Alpha_inst"
            boundingCylinderRadius: f32 = 300
            boundingCylinderHeight: f32 = 300
            initialSubmeshToHide: string = "Hologram_Temp_A_MAT"
            materialOverride: list[embed] = {
                SkinMeshDataProperties_MaterialOverride {
                    Material: link = "Characters/TFT_Choncc_Props/Skins/Skin3/Materials/ArtToys_Red_Mat"
                    Submesh: string = "ArtToys_Body"
                    texture: file = 0x3e2aa79fc292a36f
                }
            }
            submeshRenderOrder: string = "Home Face_A Face_B Face_C Face_D"
            overrideBoundingBox: option[vec3] = { 2000, 200, 2000 }
            EmitterSubmeshAvatarToHide: string = "Eyes Mouth"
            initialSubmeshShadowsToHide: string = "Phiz_A Baby Scissors Phiz_B Needles_A Baguette_A CakeA Omelerice Smears Needles_B Needles_D Needles_C Ribbon"
            rigPoseModifierData: list[pointer] = {
                ConformToPathRigPoseModifierData {
                    mStartingJointName: hash = "tail1"
                    mEndingJointName: hash = "tail4"
                    mDefaultMaskName: hash = 0x7136e1bc
                    mMaxBoneAngle: f32 = 45
                    mDampingValue: f32 = 30
                    mVelMultiplier: f32 = -0.25
                }
            }
            fresnelColor: rgba = { 17, 150, 2, 255 }
            ReducedBoneSkinning: bool = true
            InitialSubmeshAvatarToHide: string = "Eye_A Eye_B Screen_B"
            materialController: pointer = 0xeaf8e31e {}
            brushAlphaOverride: f32 = 0.6
        }
        idleParticlesEffects: list[embed] = {
            SkinCharacterDataProperties_CharacterIdleEffect {
                effectKey: hash = 0xab656bba
                boneName: string = "Root"
                Position: vec3 = { 0, 10, -300 }
                targetBoneName: string = "Hat_End"
                effectName: string = "TFT_Jinx_GoldMine_Idle"
            }
        }
        mResourceResolver: link = "Characters/TFT_GoldMine/Skins/Skin13/Resources"
        objectPath: hash = "Characters/TFT_GoldMine/Skins/Skin13"
        armorMaterial: string = "Metal"
        emoteBuffbone: string = ""
        godrayFXbone: string = ""
        championSkinId: i32 = 170
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = { "SightWardSkin140", "TFT_GoldMine", "TFT_GoldMineSkin02" }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "SightWard_Skin140"
                    bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                    Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                    voiceOver: bool = true
                }
            }
        }
        iconCircle: option[file] = 0xa38f62d49a9d3282
        iconSquare: option[file] = 0xa38f62d49a9d3282
        healthBarData: embed = CharacterHealthBarDataRecord {
            hpPerTick: f32 = 1
            unitHealthBarStyle: u8 = 15
            showWhileUntargetable: bool = true
            AlphaOutWhileUntargetable: bool = false
        }
        mAdditionalResourceResolvers: list[link] = { "Characters/TFT7_Nursery_BabyDragon/Skins/Skin0/Resources", "Characters/TFT7_Nursery_BabyDragon/Skins/Skin1/Resources", "Characters/TFT7_Nursery_BabyDragon/Skins/Skin2/Resources" }
        metaDataTags: string = "skinline:skt"
        emoteLoadout: hash = 0xfae7947f
        defaultAnimations: list[string] = { "Buffbones", "" }
        skinClassification: u32 = 2
        skinParent: i32 = 93
    }
    "Characters/TFT4_LunarRevel_Boat/Skins/Skin0" = SkinCharacterDataProperties {
        championSkinName: string = "TFT_GoldMine_LunarRevel_City"
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/TFT_GoldMine/Animations/Skin13"
        }
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skl"
            simpleSkin: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skn"
            texture: file = 0x43537bd0f3b684e6
            SkinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            castShadows: bool = false
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            Material: link = "Characters/TFT4_LunarRevel_Boat/Skins/Skin0/Materials/Diffuse_Alpha_inst"
            boundingCylinderRadius: f32 = 300
            boundingCylinderHeight: f32 = 300
            initialSubmeshToHide: string = "Hologram_Temp_A_MAT"
            materialOverride: list[embed] = {
                SkinMeshDataProperties_MaterialOverride {
                    Material: link = "Characters/TFT_Choncc_Props/Skins/Skin3/Materials/ArtToys_Red_Mat"
                    Submesh: string = "ArtToys_Body"
                    texture: file = 0x3e2aa79fc292a36f
                }
            }
            submeshRenderOrder: string = "Home Face_A Face_B Face_C Face_D"
            overrideBoundingBox: option[vec3] = { 2000, 200, 2000 }
            EmitterSubmeshAvatarToHide: string = "Eyes Mouth"
            initialSubmeshShadowsToHide: string = "Phiz_A Baby Scissors Phiz_B Needles_A Baguette_A CakeA Omelerice Smears Needles_B Needles_D Needles_C Ribbon"
            rigPoseModifierData: list[pointer] = {
                ConformToPathRigPoseModifierData {
                    mStartingJointName: hash = "tail1"
                    mEndingJointName: hash = "tail4"
                    mDefaultMaskName: hash = 0x7136e1bc
                    mMaxBoneAngle: f32 = 45
                    mDampingValue: f32 = 30
                    mVelMultiplier: f32 = -0.25
                }
            }
            fresnelColor: rgba = { 17, 150, 2, 255 }
            ReducedBoneSkinning: bool = true
            InitialSubmeshAvatarToHide: string = "Eye_A Eye_B Screen_B"
            materialController: pointer = 0xeaf8e31e {}
            brushAlphaOverride: f32 = 0.6
        }
        idleParticlesEffects: list[embed] = {
            SkinCharacterDataProperties_CharacterIdleEffect {
                effectKey: hash = 0xab656bba
                boneName: string = "Root"
                Position: vec3 = { 0, 10, -300 }
                targetBoneName: string = "Hat_End"
                effectName: string = "TFT_Jinx_GoldMine_Idle"
            }
        }
        mResourceResolver: link = "Characters/TFT_GoldMine/Skins/Skin13/Resources"
        objectPath: hash = "Characters/TFT_GoldMine/Skins/Skin13"
        armorMaterial: string = "Metal"
        emoteBuffbone: string = ""
        godrayFXbone: string = ""
        championSkinId: i32 = 170
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = { "SightWardSkin140", "TFT_GoldMine", "TFT_GoldMineSkin02" }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "SightWard_Skin140"
                    bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                    Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                    voiceOver: bool = true
                }
            }
        }
        iconCircle: option[file] = 0xa38f62d49a9d3282
        iconSquare: option[file] = 0xa38f62d49a9d3282
        healthBarData: embed = CharacterHealthBarDataRecord {
            hpPerTick: f32 = 1
            unitHealthBarStyle: u8 = 15
            showWhileUntargetable: bool = true
            AlphaOutWhileUntargetable: bool = false
        }
        mAdditionalResourceResolvers: list[link] = { "Characters/TFT7_Nursery_BabyDragon/Skins/Skin0/Resources", "Characters/TFT7_Nursery_BabyDragon/Skins/Skin1/Resources", "Characters/TFT7_Nursery_BabyDragon/Skins/Skin2/Resources" }
        metaDataTags: string = "skinline:skt"
        emoteLoadout: hash = 0xfae7947f
        defaultAnimations: list[string] = { "Buffbones", "" }
        skinClassification: u32 = 2
        skinParent: i32 = 93
    }
    "Characters/TFT_GoldMine/Skins/Skin13/Resources" = ResourceResolver {
        resourceMap: map[hash,link] = {
            0xab656bba = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GoldMine_Idle"
            0xa096c3ba = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GetGold"
            0x52e51db3 = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GoldMine_Spawn"
        }
    }
    "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Resources" = ResourceResolver {
        resourceMap: map[hash,link] = {
            0xab656bba = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GoldMine_Idle"
            0xa096c3ba = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GetGold"
            0x52e51db3 = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GoldMine_Spawn"
        }
    }
    "Characters/TFT_Choncc_Props/Skins/Skin11/Resources" = ResourceResolver {
        resourceMap: map[hash,link] = {
            0xab656bba = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GoldMine_Idle"
            0xa096c3ba = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GetGold"
            0x52e51db3 = "Maps/Shipping/Map22/Particles/TFT_Arenas/TFT_LunarRevel_City_GoldMine_Spawn"
        }
    }
    "Characters/TFTEvent5YR_Prop/Animations/Skin1" = animationGraphData {
        mCascadeBlendValue: f32 = 0
        mTrackDataMap: map[hash,embed] = {
            "Default" = TrackData {
                mPriority: u8 = 1
                mBlendMode: u8 = 1
                mBlendWeight: f32 = 0
            }
        }
        objectPath: hash = "Characters/TFTEvent5YR_Prop/Animations/Skin1"
        mClipDataMap: map[hash,pointer] = {
            0xa6cf6550 = AtomicClipData {
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = 0xcd7275ac2a24f69b
                }
                mEventDataMap: map[hash,pointer] = {
                    "01" = ParticleEventData {
                        mEffectKey: hash = "TFT_Choncc_idle_01"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "Camera_001"
                                mTargetBoneName: hash = "Root"
                            }
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 6
                        mName: hash = "DeathVfx"
                        mEndFrame: f32 = 3
                        mIsDetachable: bool = true
                        mEffectName: string = "DATA/Particles/missFortune_passive_buf.troy"
                        mFireIfAnimationEndsEarly: bool = true
                        mEnemyEffectKey: hash = 0x52e51db3
                        SkipIfPastEndFrame: bool = true
                        mScalePlaySpeedWithAnimation: bool = true
                        Scale: f32 = 0.9
                    }
                    "Audio_Intro" = SoundEventData {
                        mSoundName: string = "Play_TFT_Mus_StarGuardian_trans_intro"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.1
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 128
                        ConditionClipTransitionType: u16 = 0
                        mName: hash = 0x0e4aed30
                    }
                    0x624c9004 = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { "GoldMine_MAT", "waterfallA", "waterfallB" }
                        mHideSubmeshList: list[hash] = { "Away", "PilotlampA", "Cover" }
                        mStartFrame: f32 = 52
                        mEndFrame: f32 = 80
                        ApplyOnlyToAvatarMeshes: bool = true
                    }
                    0x4205452b = IdleParticlesVisibilityEventData {
                        mShow: bool = true
                        mStartFrame: f32 = 8
                        mFireIfAnimationEndsEarly: bool = true
                    }
                    "Fade" = FadeEventData {
                        mName: hash = "Fade"
                        mStartFrame: f32 = 74
                        mEndFrame: f32 = 84
                        mTimeToFade: f32 = 0.3333
                        mTargetAlpha: f32 = 0
                    }
                    "L_Horn" = JointSnapEventData {
                        mJointNameToOverride: hash = "R_Horn1"
                        mJointNameToSnapTo: hash = "R_Horn_WORLD"
                        mStartFrame: f32 = 30
                        mEndFrame: f32 = 16
                    }
                    0x0220ed9e = FaceTargetEventData {}
                }
                EndFrame: f32 = 300
                mFlags: u32 = 2
                startFrame: f32 = 22
                mTickDuration: f32 = 0.0167
                mUpdaterResourceData: pointer = UpdaterResourceData {}
                mMaskDataName: hash = "levelup"
                mSyncGroupDataName: hash = "Dance"
            }
            "Idle1" = SequencerClipData {
                mClipNameList: list[hash] = { 0x8dfb9419, "Idle1_Base", "Spawn" }
                mEventDataMap: map[hash,pointer] = {
                    "Spawn" = SoundEventData {
                        mSoundName: string = "Play_TFT_Mus_StarGuardian_trans_intro"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.1
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 128
                        ConditionClipTransitionType: u16 = 0
                        mName: hash = 0x0e4aed30
                    }
                    "Idle2" = ParticleEventData {
                        mEffectKey: hash = "TFT_Choncc_idle_01"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "Camera_001"
                                mTargetBoneName: hash = "Root"
                            }
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 6
                        mName: hash = "DeathVfx"
                        mEndFrame: f32 = 3
                        mIsDetachable: bool = true
                        mEffectName: string = "DATA/Particles/missFortune_passive_buf.troy"
                        mFireIfAnimationEndsEarly: bool = true
                        mEnemyEffectKey: hash = 0x52e51db3
                        SkipIfPastEndFrame: bool = true
                        mScalePlaySpeedWithAnimation: bool = true
                        Scale: f32 = 0.9
                    }
                    0x3248427e = IdleParticlesVisibilityEventData {
                        mShow: bool = true
                        mStartFrame: f32 = 8
                        mFireIfAnimationEndsEarly: bool = true
                    }
                    "Vis" = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { "GoldMine_MAT", "waterfallA", "waterfallB" }
                        mHideSubmeshList: list[hash] = { "Away", "PilotlampA", "Cover" }
                        mStartFrame: f32 = 52
                        mEndFrame: f32 = 80
                        ApplyOnlyToAvatarMeshes: bool = true
                    }
                }
                mFlags: u32 = 2
            }
            "Click" = ConditionBoolClipData {
                # Updater: pointer variants seen: LogicDriverBoolParametricUpdater
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    # driver: pointer variants seen: IsAnimationPlayingDynamicMaterialBoolDriver, SubmeshVisibilityBoolDriver
                    driver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                        mAnimationNames: list[hash] = { 0xf318e52f, "Idle_Off1", 0xd7db7dde }
                    }
                }
                mTrueConditionClipName: hash = "Idle_Off1"
                mFalseConditionClipName: hash = 0xdf908fdf
                mChangeAnimationMidPlay: bool = true
                mPlayAnimChangeFromBeginning: bool = true
            }
            "Idle1" = SelectorClipData {
                mFlags: u32 = 2
                mSelectorPairDataList: list[embed] = {
                    SelectorPairData {
                        mClipName: hash = "Idle01"
                        mProbability: f32 = 60
                    }
                }
            }
            "levelup" = ParallelClipData {
                mClipNameList: list[hash] = { 0x98307911, "Idle2", "Idle" }
                mFlags: u32 = 8
            }
            0xd2cbbbce = ConditionFloatClipData {
                mFlags: u32 = 8
                mConditionFloatPairDataList: list[embed] = {
                    ConditionFloatPairData {
                        mClipName: hash = "Spawn"
                        mValue: f32 = 1
                        mHoldAnimationToHigher: f32 = 1
                        mHoldAnimationToLower: f32 = 5
                    }
                }
                # Updater: pointer variants seen: TftArenaOwnerLevelParametricUpdater, TftArenaOwnerStreakParametricUpdater
                Updater: pointer = TftArenaOwnerLevelParametricUpdater {}
                mChangeAnimationMidPlay: bool = true
            }
        }
        mBlendDataTable: map[u64,pointer] = {
            6247030502141246797 = TimeBlendData {
                mTime: f32 = 0
            }
            14586015601959429423 = TransitionClipBlendData {
                mClipName: hash = "Idle_Off1"
            }
        }
        mMaskDataMap: map[hash,embed] = {
            "levelup" = MaskData {
                mWeightList: list[f32] = { 0, 1 }
            }
        }
        mSyncGroupDataMap: map[hash,embed] = {
            "Dance" = SyncGroupData {
                mType: u32 = 1
            }
        }
    }
    "Characters/TFT_Choncc_Props/Animations/Skin10" = animationGraphData {
        mCascadeBlendValue: f32 = 0
        mTrackDataMap: map[hash,embed] = {
            "Default" = TrackData {
                mPriority: u8 = 1
                mBlendMode: u8 = 1
                mBlendWeight: f32 = 0
            }
        }
        objectPath: hash = "Characters/TFTEvent5YR_Prop/Animations/Skin1"
        mClipDataMap: map[hash,pointer] = {
            0xa6cf6550 = AtomicClipData {
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = 0xcd7275ac2a24f69b
                }
                mEventDataMap: map[hash,pointer] = {
                    "01" = ParticleEventData {
                        mEffectKey: hash = "TFT_Choncc_idle_01"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "Camera_001"
                                mTargetBoneName: hash = "Root"
                            }
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 6
                        mName: hash = "DeathVfx"
                        mEndFrame: f32 = 3
                        mIsDetachable: bool = true
                        mEffectName: string = "DATA/Particles/missFortune_passive_buf.troy"
                        mFireIfAnimationEndsEarly: bool = true
                        mEnemyEffectKey: hash = 0x52e51db3
                        SkipIfPastEndFrame: bool = true
                        mScalePlaySpeedWithAnimation: bool = true
                        Scale: f32 = 0.9
                    }
                    "Audio_Intro" = SoundEventData {
                        mSoundName: string = "Play_TFT_Mus_StarGuardian_trans_intro"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.1
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 128
                        ConditionClipTransitionType: u16 = 0
                        mName: hash = 0x0e4aed30
                    }
                    0x624c9004 = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { "GoldMine_MAT", "waterfallA", "waterfallB" }
                        mHideSubmeshList: list[hash] = { "Away", "PilotlampA", "Cover" }
                        mStartFrame: f32 = 52
                        mEndFrame: f32 = 80
                        ApplyOnlyToAvatarMeshes: bool = true
                    }
                    0x4205452b = IdleParticlesVisibilityEventData {
                        mShow: bool = true
                        mStartFrame: f32 = 8
                        mFireIfAnimationEndsEarly: bool = true
                    }
                    "Fade" = FadeEventData {
                        mName: hash = "Fade"
                        mStartFrame: f32 = 74
                        mEndFrame: f32 = 84
                        mTimeToFade: f32 = 0.3333
                        mTargetAlpha: f32 = 0
                    }
                    "L_Horn" = JointSnapEventData {
                        mJointNameToOverride: hash = "R_Horn1"
                        mJointNameToSnapTo: hash = "R_Horn_WORLD"
                        mStartFrame: f32 = 30
                        mEndFrame: f32 = 16
                    }
                    0x0220ed9e = FaceTargetEventData {}
                }
                EndFrame: f32 = 300
                mFlags: u32 = 2
                startFrame: f32 = 22
                mTickDuration: f32 = 0.0167
                mUpdaterResourceData: pointer = UpdaterResourceData {}
                mMaskDataName: hash = "levelup"
                mSyncGroupDataName: hash = "Dance"
            }
            "Idle1" = SequencerClipData {
                mClipNameList: list[hash] = { 0x8dfb9419, "Idle1_Base", "Spawn" }
                mEventDataMap: map[hash,pointer] = {
                    "Spawn" = SoundEventData {
                        mSoundName: string = "Play_TFT_Mus_StarGuardian_trans_intro"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.1
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 128
                        ConditionClipTransitionType: u16 = 0
                        mName: hash = 0x0e4aed30
                    }
                    "Idle2" = ParticleEventData {
                        mEffectKey: hash = "TFT_Choncc_idle_01"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "Camera_001"
                                mTargetBoneName: hash = "Root"
                            }
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 6
                        mName: hash = "DeathVfx"
                        mEndFrame: f32 = 3
                        mIsDetachable: bool = true
                        mEffectName: string = "DATA/Particles/missFortune_passive_buf.troy"
                        mFireIfAnimationEndsEarly: bool = true
                        mEnemyEffectKey: hash = 0x52e51db3
                        SkipIfPastEndFrame: bool = true
                        mScalePlaySpeedWithAnimation: bool = true
                        Scale: f32 = 0.9
                    }
                    0x3248427e = IdleParticlesVisibilityEventData {
                        mShow: bool = true
                        mStartFrame: f32 = 8
                        mFireIfAnimationEndsEarly: bool = true
                    }
                    "Vis" = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { "GoldMine_MAT", "waterfallA", "waterfallB" }
                        mHideSubmeshList: list[hash] = { "Away", "PilotlampA", "Cover" }
                        mStartFrame: f32 = 52
                        mEndFrame: f32 = 80
                        ApplyOnlyToAvatarMeshes: bool = true
                    }
                }
                mFlags: u32 = 2
            }
            "Click" = ConditionBoolClipData {
                # Updater: pointer variants seen: LogicDriverBoolParametricUpdater
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    # driver: pointer variants seen: IsAnimationPlayingDynamicMaterialBoolDriver, SubmeshVisibilityBoolDriver
                    driver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                        mAnimationNames: list[hash] = { 0xf318e52f, "Idle_Off1", 0xd7db7dde }
                    }
                }
                mTrueConditionClipName: hash = "Idle_Off1"
                mFalseConditionClipName: hash = 0xdf908fdf
                mChangeAnimationMidPlay: bool = true
                mPlayAnimChangeFromBeginning: bool = true
            }
            "Idle1" = SelectorClipData {
                mFlags: u32 = 2
                mSelectorPairDataList: list[embed] = {
                    SelectorPairData {
                        mClipName: hash = "Idle01"
                        mProbability: f32 = 60
                    }
                }
            }
            "levelup" = ParallelClipData {
                mClipNameList: list[hash] = { 0x98307911, "Idle2", "Idle" }
                mFlags: u32 = 8
            }
            0xd2cbbbce = ConditionFloatClipData {
                mFlags: u32 = 8
                mConditionFloatPairDataList: list[embed] = {
                    ConditionFloatPairData {
                        mClipName: hash = "Spawn"
                        mValue: f32 = 1
                        mHoldAnimationToHigher: f32 = 1
                        mHoldAnimationToLower: f32 = 5
                    }
                }
                # Updater: pointer variants seen: TftArenaOwnerLevelParametricUpdater, TftArenaOwnerStreakParametricUpdater
                Updater: pointer = TftArenaOwnerLevelParametricUpdater {}
                mChangeAnimationMidPlay: bool = true
            }
        }
        mBlendDataTable: map[u64,pointer] = {
            6247030502141246797 = TimeBlendData {
                mTime: f32 = 0
            }
            14586015601959429423 = TransitionClipBlendData {
                mClipName: hash = "Idle_Off1"
            }
        }
        mMaskDataMap: map[hash,embed] = {
            "levelup" = MaskData {
                mWeightList: list[f32] = { 0, 1 }
            }
        }
        mSyncGroupDataMap: map[hash,embed] = {
            "Dance" = SyncGroupData {
                mType: u32 = 1
            }
        }
    }
    "Characters/TFT_StarGuardian_Props/Animations/Skin7" = animationGraphData {
        mCascadeBlendValue: f32 = 0
        mTrackDataMap: map[hash,embed] = {
            "Default" = TrackData {
                mPriority: u8 = 1
                mBlendMode: u8 = 1
                mBlendWeight: f32 = 0
            }
        }
        objectPath: hash = "Characters/TFTEvent5YR_Prop/Animations/Skin1"
        mClipDataMap: map[hash,pointer] = {
            0xa6cf6550 = AtomicClipData {
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = 0xcd7275ac2a24f69b
                }
                mEventDataMap: map[hash,pointer] = {
                    "01" = ParticleEventData {
                        mEffectKey: hash = "TFT_Choncc_idle_01"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "Camera_001"
                                mTargetBoneName: hash = "Root"
                            }
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 6
                        mName: hash = "DeathVfx"
                        mEndFrame: f32 = 3
                        mIsDetachable: bool = true
                        mEffectName: string = "DATA/Particles/missFortune_passive_buf.troy"
                        mFireIfAnimationEndsEarly: bool = true
                        mEnemyEffectKey: hash = 0x52e51db3
                        SkipIfPastEndFrame: bool = true
                        mScalePlaySpeedWithAnimation: bool = true
                        Scale: f32 = 0.9
                    }
                    "Audio_Intro" = SoundEventData {
                        mSoundName: string = "Play_TFT_Mus_StarGuardian_trans_intro"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.1
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 128
                        ConditionClipTransitionType: u16 = 0
                        mName: hash = 0x0e4aed30
                    }
                    0x624c9004 = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { "GoldMine_MAT", "waterfallA", "waterfallB" }
                        mHideSubmeshList: list[hash] = { "Away", "PilotlampA", "Cover" }
                        mStartFrame: f32 = 52
                        mEndFrame: f32 = 80
                        ApplyOnlyToAvatarMeshes: bool = true
                    }
                    0x4205452b = IdleParticlesVisibilityEventData {
                        mShow: bool = true
                        mStartFrame: f32 = 8
                        mFireIfAnimationEndsEarly: bool = true
                    }
                    "Fade" = FadeEventData {
                        mName: hash = "Fade"
                        mStartFrame: f32 = 74
                        mEndFrame: f32 = 84
                        mTimeToFade: f32 = 0.3333
                        mTargetAlpha: f32 = 0
                    }
                    "L_Horn" = JointSnapEventData {
                        mJointNameToOverride: hash = "R_Horn1"
                        mJointNameToSnapTo: hash = "R_Horn_WORLD"
                        mStartFrame: f32 = 30
                        mEndFrame: f32 = 16
                    }
                    0x0220ed9e = FaceTargetEventData {}
                }
                EndFrame: f32 = 300
                mFlags: u32 = 2
                startFrame: f32 = 22
                mTickDuration: f32 = 0.0167
                mUpdaterResourceData: pointer = UpdaterResourceData {}
                mMaskDataName: hash = "levelup"
                mSyncGroupDataName: hash = "Dance"
            }
            "Idle1" = SequencerClipData {
                mClipNameList: list[hash] = { 0x8dfb9419, "Idle1_Base", "Spawn" }
                mEventDataMap: map[hash,pointer] = {
                    "Spawn" = SoundEventData {
                        mSoundName: string = "Play_TFT_Mus_StarGuardian_trans_intro"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.1
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 128
                        ConditionClipTransitionType: u16 = 0
                        mName: hash = 0x0e4aed30
                    }
                    "Idle2" = ParticleEventData {
                        mEffectKey: hash = "TFT_Choncc_idle_01"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "Camera_001"
                                mTargetBoneName: hash = "Root"
                            }
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 6
                        mName: hash = "DeathVfx"
                        mEndFrame: f32 = 3
                        mIsDetachable: bool = true
                        mEffectName: string = "DATA/Particles/missFortune_passive_buf.troy"
                        mFireIfAnimationEndsEarly: bool = true
                        mEnemyEffectKey: hash = 0x52e51db3
                        SkipIfPastEndFrame: bool = true
                        mScalePlaySpeedWithAnimation: bool = true
                        Scale: f32 = 0.9
                    }
                    0x3248427e = IdleParticlesVisibilityEventData {
                        mShow: bool = true
                        mStartFrame: f32 = 8
                        mFireIfAnimationEndsEarly: bool = true
                    }
                    "Vis" = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { "GoldMine_MAT", "waterfallA", "waterfallB" }
                        mHideSubmeshList: list[hash] = { "Away", "PilotlampA", "Cover" }
                        mStartFrame: f32 = 52
                        mEndFrame: f32 = 80
                        ApplyOnlyToAvatarMeshes: bool = true
                    }
                }
                mFlags: u32 = 2
            }
            "Click" = ConditionBoolClipData {
                # Updater: pointer variants seen: LogicDriverBoolParametricUpdater
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    # driver: pointer variants seen: IsAnimationPlayingDynamicMaterialBoolDriver, SubmeshVisibilityBoolDriver
                    driver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                        mAnimationNames: list[hash] = { 0xf318e52f, "Idle_Off1", 0xd7db7dde }
                    }
                }
                mTrueConditionClipName: hash = "Idle_Off1"
                mFalseConditionClipName: hash = 0xdf908fdf
                mChangeAnimationMidPlay: bool = true
                mPlayAnimChangeFromBeginning: bool = true
            }
            "Idle1" = SelectorClipData {
                mFlags: u32 = 2
                mSelectorPairDataList: list[embed] = {
                    SelectorPairData {
                        mClipName: hash = "Idle01"
                        mProbability: f32 = 60
                    }
                }
            }
            "levelup" = ParallelClipData {
                mClipNameList: list[hash] = { 0x98307911, "Idle2", "Idle" }
                mFlags: u32 = 8
            }
            0xd2cbbbce = ConditionFloatClipData {
                mFlags: u32 = 8
                mConditionFloatPairDataList: list[embed] = {
                    ConditionFloatPairData {
                        mClipName: hash = "Spawn"
                        mValue: f32 = 1
                        mHoldAnimationToHigher: f32 = 1
                        mHoldAnimationToLower: f32 = 5
                    }
                }
                # Updater: pointer variants seen: TftArenaOwnerLevelParametricUpdater, TftArenaOwnerStreakParametricUpdater
                Updater: pointer = TftArenaOwnerLevelParametricUpdater {}
                mChangeAnimationMidPlay: bool = true
            }
        }
        mBlendDataTable: map[u64,pointer] = {
            6247030502141246797 = TimeBlendData {
                mTime: f32 = 0
            }
            14586015601959429423 = TransitionClipBlendData {
                mClipName: hash = "Idle_Off1"
            }
        }
        mMaskDataMap: map[hash,embed] = {
            "levelup" = MaskData {
                mWeightList: list[f32] = { 0, 1 }
            }
        }
        mSyncGroupDataMap: map[hash,embed] = {
            "Dance" = SyncGroupData {
                mType: u32 = 1
            }
        }
    }
    "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8" = VfxSystemDefinitionData {
        complexEmitterDefinitionData: list[pointer] = {
            VfxEmitterDefinitionData {
                rate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                particleLifetime: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                emitterName: string = "yingxiang4"
                # primitive: pointer variants seen: VfxPrimitiveAttachedMesh, VfxPrimitiveMesh, VfxPrimitiveRay, VfxPrimitiveArbitraryQuad, VfxPrimitiveCameraTrail, VfxPrimitiveArbitraryTrail, VfxPrimitiveNonRenderable, VfxPrimitiveBeam, VfxPrimitivePlanarProjection, VfxPrimitiveCameraSegmentBeam, VfxPrimitiveCameraUnitQuad
                primitive: pointer = VfxPrimitiveAttachedMesh {
                    mMesh: embed = VfxMeshDefinitionData {
                        mLockMeshToAttachment: bool = true
                        mSubmeshesToDraw: list[hash] = { "ElectronicOrgan_C", "Home", "HomeCap" }
                        mSimpleMeshName: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT_ArenaSkin_CafeCuties_Sky_Mesh.scb"
                        mMeshName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.skn"
                        mMeshSkeletonName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.skl"
                        mAnimationName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.anm"
                        mSubmeshesToDrawAlways: list[hash] = { "LotusLeaf_A", "LotusLeaf_B", "LotusLeaf_C" }
                    }
                    UseAvatarSpecificSubmeshMask: bool = true
                    AlignPitchToCamera: bool = true
                    AlignYawToCamera: bool = true
                }
                blendMode: u8 = 4
                Color: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                    }
                    constantValue: vec4 = { 0, 0, 0, 1 }
                }
                pass: i16 = 11
                alphaRef: u8 = 0
                depthBiasFactors: vec2 = { -1, -2 }
                miscRenderFlags: u8 = 1
                isUniformScale: flag = true
                birthScale0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                texture: string = "ASSETS/Characters/TFT_Set10Carousel_Props/Skins/Set10/Particles/TFT_Set10_Crousel_BackGround_Alpha57.tex"
                bindWeight: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                birthColor: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                    }
                    constantValue: vec4 = { 0, 0, 0, 1 }
                }
                reflectionDefinition: pointer = VfxReflectionDefinitionData {
                    Fresnel: f32 = 0.02
                    fresnelColor: vec4 = { 0, 0.8715, 0.8988, 1 }
                    reflectionFresnelColor: vec4 = { 1, 1, 1, 0.62 }
                    reflectionMapTexture: string = "ASSETS/Shared/Particles/Generic_White_Cubemap.dds"
                    reflectionOpacityDirect: f32 = -1
                    reflectionOpacityGlancing: f32 = 0.1
                    reflectionFresnel: f32 = 0.15
                }
                isSingleParticle: flag = true
                meshRenderFlags: u8 = 0
                stencilMode: u8 = 2
                isGroundLayer: flag = true
                # SpawnShape: pointer variants seen: VfxShapeBox, VfxShapeLegacy, VfxShapeCylinder, VfxShapeSphere
                SpawnShape: pointer = VfxShapeBox {
                    flags: u8 = 1
                    Size: vec3 = { 200, 25, 300 }
                }
                falloffTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT5_PoolParty_DefaultFalloff.tex"
                particleColorTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/color-hold.tex"
                isRandomStartFrame: flag = true
                isRotationEnabled: flag = true
                birthRotation0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                scale0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                numFrames: u16 = 4
                texDiv: vec2 = { 4, 1 }
                particleLinger: option[f32] = 5
                EmitterPosition: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                fieldCollectionDefinition: pointer = VfxFieldCollectionDefinitionData {
                    fieldNoiseDefinitions: list[embed] = {
                        VfxFieldNoiseDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            Frequency: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            velocityDelta: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            axisFraction: vec3 = { 1, 1, 1 }
                        }
                    }
                    fieldAttractionDefinitions: list[embed] = {
                        VfxFieldAttractionDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            acceleration: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                    }
                    fieldAccelerationDefinitions: list[embed] = {
                        VfxFieldAccelerationDefinitionData {
                            acceleration: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            isLocalSpace: bool = false
                        }
                    }
                    fieldDragDefinitions: list[embed] = {
                        VfxFieldDragDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            strength: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                    }
                    fieldOrbitalDefinitions: list[embed] = {
                        VfxFieldOrbitalDefinitionData {
                            direction: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            isLocalSpace: bool = false
                        }
                    }
                }
                importance: u8 = 3
                birthVelocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                birthDrag: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                worldAcceleration: embed = IntegratedValueVector3 {
                    constantValue: vec3 = { 0, -30, 0 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                softParticleParams: pointer = VfxSoftParticleDefinitionData {
                    deltaIn: f32 = 55
                    deltaOut: f32 = 20
                    beginIn: f32 = 1
                    0x3bf176bc: u8 = 2
                    beginOut: f32 = 1
                }
                alphaErosionDefinition: pointer = VfxAlphaErosionDefinitionData {
                    erosionDriveCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    erosionFeatherIn: f32 = 0.15
                    erosionFeatherOut: f32 = 0.5
                    erosionSliceWidth: f32 = 1
                    erosionMapName: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT12_Senna_Base_SmokeErode.tex"
                    erosionMapChannelMixer: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    erosionMapAddressMode: u8 = 0
                    UseLingerErosionDriveCurve: bool = true
                    LingerErosionDriveCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    erosionDriveSource: u8 = 1
                }
                isDirectionOriented: flag = true
                birthRotationalVelocity0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                isLocalOrientation: flag = false
                directionVelocityScale: f32 = 0.01
                textureMult: pointer = VfxTextureMultDefinitionData {
                    textureMult: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/PetPenguKnight_Set5Up_Shimmer.tex"
                    birthUvScrollRateMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    texAddressModeMult: u8 = 2
                    UvRotationMult: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    uvScaleMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    birthUvRotateRateMult: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthUVOffsetMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    texDivMult: vec2 = { 2, 2 }
                    ParticleIntegratedUvScrollMult: embed = IntegratedValueVector2 {
                        constantValue: vec2 = { 0, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    TextureMultFilpV: flag = true
                    emitterUvScrollRateMult: vec2 = { 0.1, -0.15 }
                    uvTransformCenterMult: vec2 = { 0.5, 0.3 }
                    ParticleIntegratedUvRotateMult: embed = IntegratedValueFloat {
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                        constantValue: f32 = 0.1
                    }
                    uvScrollAlphaMult: flag = false
                    TextureMultFilpU: flag = true
                    uvScrollClampMult: flag = true
                    flexBirthUVScrollRateMult: pointer = FlexValueVector2 {
                        mValue: embed = ValueVector2 {
                            constantValue: vec2 = { 1, 1 }
                            dynamics: pointer = VfxAnimatedVector2fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 0.0343, 0.0686 }
                                values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                            }
                        }
                        mFlexID: u32 = 1
                    }
                }
                colorLookUpTypeY: u8 = 3
                0xcb13aff1: f32 = -35
                lifetime: option[f32] = 1
                disableBackfaceCull: bool = true
                texAddressModeBase: u8 = 2
                uvRotation: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                childParticleSetDefinition: pointer = VfxChildParticleSetDefinitionData {
                    childrenIdentifiers: list[embed] = {
                        VfxChildIdentifier {
                            Effect: link = "Maps/Particles/TFT/Set14/Lux/Lux_idle_Level1_02"
                            effectKey: hash = "TFT_AprilFool_Props_Skin01_TFT_AprilFool_Win_VFX04_Trail"
                        }
                    }
                    boneToSpawnAt: list[string] = { "C_Buffbone_Glb_RArm_Loc", "Butterfly_Root", "Root" }
                    ParentInheritanceDefinition: pointer = VfxParentInheritanceParams {
                        Mode: u8 = 24
                        RelativeOffset: embed = ValueVector3 {
                            constantValue: vec3 = { 1.002, 1, 1 }
                            dynamics: pointer = VfxAnimatedVector3fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 1, 0.5 }
                                values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                            }
                        }
                    }
                    childEmitOnDeath: bool = true
                    childrenProbability: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                disabled: bool = true
                birthUvScrollRate: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                uvScale: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                birthUvRotateRate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                emitterLinger: option[f32] = 1
                uvParallaxScale: f32 = 1
                particleUVRotateRate: embed = IntegratedValueFloat {
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                    constantValue: f32 = 0.1
                }
                stencilRef: u8 = 7
                birthOrbitalVelocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                rotation0: embed = IntegratedValueVector3 {
                    constantValue: vec3 = { 0, -30, 0 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                birthUVOffset: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                particleUVScrollRate: embed = IntegratedValueVector2 {
                    constantValue: vec2 = { 0, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                velocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                uvMode: u8 = 1
                modulationFactor: vec4 = { 1, 1, 1, 0.22 }
                timeBeforeFirstEmission: f32 = 1.3
                WriteAlphaOnly: flag = true
                hasPostRotateOrientation: flag = true
                distortionDefinition: pointer = VfxDistortionDefinitionData {
                    distortion: f32 = 0.001
                    distortionMode: u8 = 3
                    normalMapTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/Level7_Lux_Lightidle_vfx_08_.tex"
                }
                acceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                particleLingerType: u8 = 1
                Linger: pointer = VfxLingerDefinitionData {
                    UseLingerScale: flag = true
                    LingerScale: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseSeparateLingerColor: flag = true
                    SeparateLingerColor: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    UseKeyedLingerAcceleration: flag = true
                    UseKeyedLingerVelocity: flag = true
                    KeyedLingerVelocity: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseLingerRotation: flag = true
                    LingerRotation: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseKeyedLingerDrag: flag = true
                    KeyedLingerAcceleration: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                particleIsLocalOrientation: flag = true
                Filtering: pointer = VfxEmitterFiltering {
                    keywordsExcluded: list[string] = { "ClericSoraka", "PaxSona", "Aatroxskin01" }
                    spectatorPolicy: u8 = 1
                    censorPolicy: u8 = 1
                    keywordsRequired: list[string] = { "MakerViktor" }
                }
                FlexShapeDefinition: pointer = VfxFlexShapeDefinitionData {
                    scaleBirthScaleByBoundObjectSize: f32 = 0.006
                    scaleEmitOffsetByBoundObjectSize: f32 = 0.005
                    scaleEmitOffsetByBoundObjectHeight: f32 = 0.005
                    ScaleBirthTranslationByBoundObjectSize: f32 = 0.005
                    scaleBirthScaleByBoundObjectHeight: f32 = 0.005
                    scaleBirthScaleByBoundObjectRadius: f32 = 0.005
                    scaleEmitOffsetByBoundObjectRadius: f32 = 0.005
                    flexScaleEmitOffset: pointer = FlexTypeFloat {
                        mFlexID: u32 = 1
                        mValue: f32 = 0.1
                    }
                    flexBirthTranslation: pointer = FlexValueVector3 {
                        mFlexID: u32 = 1
                        mValue: embed = ValueVector3 {
                            constantValue: vec3 = { 1.002, 1, 1 }
                            dynamics: pointer = VfxAnimatedVector3fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 1, 0.5 }
                                values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                            }
                        }
                    }
                }
                uvScrollClamp: flag = true
                colorLookUpScales: vec2 = { 1, 0.5 }
                colorLookUpOffsets: vec2 = { 0, 0.5 }
                scaleOverride: vec3 = { 18, 18, 18 }
                translationOverride: vec3 = { 0, -6000, 0 }
                useNavmeshMask: flag = true
                frameRate: f32 = 1
                birthFrameRate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                birthAcceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                startFrame: u16 = 1
                uvTransformCenter: vec2 = { 1, 1 }
                colorRenderFlags: u8 = 1
                rotationOverride: vec3 = { 0, 90, 0 }
                directionVelocityMinScale: f32 = 1.3
                doesCastShadow: flag = true
                Period: option[f32] = 2
                timeActiveDuringPeriod: option[f32] = 1
                TextureFlipV: flag = true
                HasVariableStartTime: flag = true
                Audio: pointer = VfxEmitterAudio {
                    SoundPersistent: string = "Play_sfx_tft_goldmineskin46_interest_click_away"
                }
                useEmissionMeshNormalForBirth: flag = false
                isFollowingTerrain: flag = true
                colorLookUpTypeX: u8 = 3
                paletteDefinition: pointer = VfxPaletteDefinitionData {
                    paletteTexture: string = "ASSETS/Maps/Particles/TFT/TFT_Glb_Gradient.tex"
                    paletteCount: i32 = 16
                    paletteSelector: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    palleteSrcMixColor: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    PaletteUAnimationCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    PaletteTextureAddressMode: u8 = 2
                    PaletteVAnimationCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                postRotateOrientationAxis: vec3 = { 0, 0, 45 }
                rateByVelocityFunction: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                emitterUvScrollRate: vec2 = { 0.2, 0 }
                emissionMeshScale: f32 = 0
                censorModulateValue: vec4 = { 0.3, 2, 2, 1 }
                drag: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                MaximumRateByVelocity: option[f32] = 8
                IsEmitterSpace: flag = true
                birthRotationalAcceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                colorblindVisibility: u8 = 1
                emissionMeshName: string = "ASSETS/Maps/Particles/TFT/Set17_Observatory/Observatory_Bg_Circle_Right_Mesh.scb"
                emissionSurfaceDefinition: pointer = VfxEmissionSurfaceData {}
                StencilReferenceId: hash = 0x0d0be728
                0xd1ee8634: flag = true
                flexScaleBirthScale: pointer = FlexTypeFloat {
                    mFlexID: u32 = 1
                    mValue: f32 = 0.1
                }
                FlexInstanceScale: pointer = FlexTypeFloat {
                    mFlexID: u32 = 1
                    mValue: f32 = 0.1
                }
                isTexturePixelated: bool = true
                ChanceToNotExist: f32 = 0.2
                TextureFlipU: flag = true
                materialOverrideDefinitions: list[embed] = {
                    VfxMaterialOverrideDefinitionData {
                        baseTexture: file = 0x8f1bdad93222d028
                        subMeshName: option[string] = "Body"
                        Material: link = "Characters/AurelionSol/Skins/Skin11/Materials/HKG_Body_Translusent_Mat_inst"
                        overrideBlendMode: u32 = 2
                        priority: i32 = 50
                        transitionTexture: file = 0x07ff117cacd92f75
                        transitionSource: u32 = 1
                    }
                }
                sliceTechniqueRange: f32 = 0.2
                SortEmittersByPos: flag = true
                flexBirthUVOffset: pointer = FlexValueVector2 {
                    mValue: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    mFlexID: u32 = 1
                }
                ParticlesShareRandomValue: flag = true
                CustomMaterial: pointer = VfxMaterialDefinitionData {
                    Material: link = "Maps/Shipping/Map22/Traits/Set16/Materials/TFT16_Trait_Freljord_FrozenStatue_baseMat_Inst"
                    materialDrivers: map[string,pointer] = {
                        "GradientBias" = 0xfbef6376 {
                            graph: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                        "LayerTint01" = VfxColorOverLifeMaterialDriver {
                            Frequency: u8 = 1
                            colors: embed = VfxAnimatedColorVariableData {
                                times: list[f32] = { 0, 0.2, 1 }
                                values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                            }
                        }
                        "Alpha" = VfxFloatOverLifeMaterialDriver {
                            Frequency: u8 = 1
                            graph: embed = VfxAnimatedFloatVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 0.2, 1 }
                                values: list[f32] = { 2, 1, 7 }
                            }
                        }
                    }
                }
                LegacySimple: pointer = VfxEmitterLegacySimple {
                    birthScale: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    Scale: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthRotation: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthRotationalVelocity: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                flexRate: pointer = FlexValueFloat {}
                offsetLifeScalingSymmetryMode: u8 = 4
                offsetLifetimeScaling: vec3 = { 0, 0, -1 }
                flexBirthRotationalVelocity0: pointer = FlexValueVector3 {
                    mFlexID: u32 = 1
                    mValue: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                renderPhaseOverride: u8 = 0
                flexParticleLifetime: pointer = FlexValueFloat {}
                flexBirthVelocity: pointer = FlexValueVector3 {
                    mFlexID: u32 = 1
                    mValue: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                flexBirthUVScrollRate: pointer = FlexValueVector2 {
                    mValue: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    mFlexID: u32 = 1
                }
            }
        }
        visibilityRadius: f32 = 12000
        particleName: string = "TFT_Set10_Carousel_Light_8"
        particlePath: string = "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8"
        flags: u16 = 197
        objectPath: hash = "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8"
        buildUpTime: f32 = 6
        drawingLayer: u8 = 1
        soundPersistentDefault: string = "Play_sfx_tft_arena_clickable"
        hudAnchorPositionFromWorldProjection: bool = false
        Transform: mtx44 = { /* mat4 */ }
        scaleDynamicallyWithAttachedBone: bool = true
        soundOnCreateDefault: string = "Play_sfx_tft_env_set10_kda_round_victory_train"
        mEyeCandy: bool = true
        overrideScaleCap: option[f32] = -1
        assetRemappingTable: list[embed] = {
            VfxAssetRemap {
                type: u32 = 1
                oldAsset: file = 0x2ef0b756875d92fb
                newAsset: string = "ASSETS/Maps/Particles/TFT/Set16/common_Smoke_Clouds_2x2_colorblind.tex"
            }
        }
        mIsPoseAfterimage: bool = true
        0x9836cd87: u8 = 7
        voiceOverOnCreateDefault: string = "Play_sfx_tft_Gromp_BasicAttack_cast"
        hudLayerDimension: f32 = 960
        selfIllumination: f32 = 1
        materialOverrideDefinitions: list[embed] = {
            VfxMaterialOverrideDefinitionData {
                baseTexture: file = 0x8f1bdad93222d028
                subMeshName: option[string] = "Body"
                Material: link = "Characters/AurelionSol/Skins/Skin11/Materials/HKG_Body_Translusent_Mat_inst"
                overrideBlendMode: u32 = 2
                priority: i32 = 50
                transitionTexture: file = 0x07ff117cacd92f75
                transitionSource: u32 = 1
            }
        }
    }
    "Maps/Particles/TFT/Set14/Lux/Level1_Lux_Skybox" = VfxSystemDefinitionData {
        complexEmitterDefinitionData: list[pointer] = {
            VfxEmitterDefinitionData {
                rate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                particleLifetime: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                emitterName: string = "yingxiang4"
                # primitive: pointer variants seen: VfxPrimitiveAttachedMesh, VfxPrimitiveMesh, VfxPrimitiveRay, VfxPrimitiveArbitraryQuad, VfxPrimitiveCameraTrail, VfxPrimitiveArbitraryTrail, VfxPrimitiveNonRenderable, VfxPrimitiveBeam, VfxPrimitivePlanarProjection, VfxPrimitiveCameraSegmentBeam, VfxPrimitiveCameraUnitQuad
                primitive: pointer = VfxPrimitiveAttachedMesh {
                    mMesh: embed = VfxMeshDefinitionData {
                        mLockMeshToAttachment: bool = true
                        mSubmeshesToDraw: list[hash] = { "ElectronicOrgan_C", "Home", "HomeCap" }
                        mSimpleMeshName: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT_ArenaSkin_CafeCuties_Sky_Mesh.scb"
                        mMeshName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.skn"
                        mMeshSkeletonName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.skl"
                        mAnimationName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.anm"
                        mSubmeshesToDrawAlways: list[hash] = { "LotusLeaf_A", "LotusLeaf_B", "LotusLeaf_C" }
                    }
                    UseAvatarSpecificSubmeshMask: bool = true
                    AlignPitchToCamera: bool = true
                    AlignYawToCamera: bool = true
                }
                blendMode: u8 = 4
                Color: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                    }
                    constantValue: vec4 = { 0, 0, 0, 1 }
                }
                pass: i16 = 11
                alphaRef: u8 = 0
                depthBiasFactors: vec2 = { -1, -2 }
                miscRenderFlags: u8 = 1
                isUniformScale: flag = true
                birthScale0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                texture: string = "ASSETS/Characters/TFT_Set10Carousel_Props/Skins/Set10/Particles/TFT_Set10_Crousel_BackGround_Alpha57.tex"
                bindWeight: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                birthColor: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                    }
                    constantValue: vec4 = { 0, 0, 0, 1 }
                }
                reflectionDefinition: pointer = VfxReflectionDefinitionData {
                    Fresnel: f32 = 0.02
                    fresnelColor: vec4 = { 0, 0.8715, 0.8988, 1 }
                    reflectionFresnelColor: vec4 = { 1, 1, 1, 0.62 }
                    reflectionMapTexture: string = "ASSETS/Shared/Particles/Generic_White_Cubemap.dds"
                    reflectionOpacityDirect: f32 = -1
                    reflectionOpacityGlancing: f32 = 0.1
                    reflectionFresnel: f32 = 0.15
                }
                isSingleParticle: flag = true
                meshRenderFlags: u8 = 0
                stencilMode: u8 = 2
                isGroundLayer: flag = true
                # SpawnShape: pointer variants seen: VfxShapeBox, VfxShapeLegacy, VfxShapeCylinder, VfxShapeSphere
                SpawnShape: pointer = VfxShapeBox {
                    flags: u8 = 1
                    Size: vec3 = { 200, 25, 300 }
                }
                falloffTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT5_PoolParty_DefaultFalloff.tex"
                particleColorTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/color-hold.tex"
                isRandomStartFrame: flag = true
                isRotationEnabled: flag = true
                birthRotation0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                scale0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                numFrames: u16 = 4
                texDiv: vec2 = { 4, 1 }
                particleLinger: option[f32] = 5
                EmitterPosition: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                fieldCollectionDefinition: pointer = VfxFieldCollectionDefinitionData {
                    fieldNoiseDefinitions: list[embed] = {
                        VfxFieldNoiseDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            Frequency: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            velocityDelta: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            axisFraction: vec3 = { 1, 1, 1 }
                        }
                    }
                    fieldAttractionDefinitions: list[embed] = {
                        VfxFieldAttractionDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            acceleration: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                    }
                    fieldAccelerationDefinitions: list[embed] = {
                        VfxFieldAccelerationDefinitionData {
                            acceleration: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            isLocalSpace: bool = false
                        }
                    }
                    fieldDragDefinitions: list[embed] = {
                        VfxFieldDragDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            strength: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                    }
                    fieldOrbitalDefinitions: list[embed] = {
                        VfxFieldOrbitalDefinitionData {
                            direction: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            isLocalSpace: bool = false
                        }
                    }
                }
                importance: u8 = 3
                birthVelocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                birthDrag: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                worldAcceleration: embed = IntegratedValueVector3 {
                    constantValue: vec3 = { 0, -30, 0 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                softParticleParams: pointer = VfxSoftParticleDefinitionData {
                    deltaIn: f32 = 55
                    deltaOut: f32 = 20
                    beginIn: f32 = 1
                    0x3bf176bc: u8 = 2
                    beginOut: f32 = 1
                }
                alphaErosionDefinition: pointer = VfxAlphaErosionDefinitionData {
                    erosionDriveCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    erosionFeatherIn: f32 = 0.15
                    erosionFeatherOut: f32 = 0.5
                    erosionSliceWidth: f32 = 1
                    erosionMapName: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT12_Senna_Base_SmokeErode.tex"
                    erosionMapChannelMixer: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    erosionMapAddressMode: u8 = 0
                    UseLingerErosionDriveCurve: bool = true
                    LingerErosionDriveCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    erosionDriveSource: u8 = 1
                }
                isDirectionOriented: flag = true
                birthRotationalVelocity0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                isLocalOrientation: flag = false
                directionVelocityScale: f32 = 0.01
                textureMult: pointer = VfxTextureMultDefinitionData {
                    textureMult: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/PetPenguKnight_Set5Up_Shimmer.tex"
                    birthUvScrollRateMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    texAddressModeMult: u8 = 2
                    UvRotationMult: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    uvScaleMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    birthUvRotateRateMult: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthUVOffsetMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    texDivMult: vec2 = { 2, 2 }
                    ParticleIntegratedUvScrollMult: embed = IntegratedValueVector2 {
                        constantValue: vec2 = { 0, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    TextureMultFilpV: flag = true
                    emitterUvScrollRateMult: vec2 = { 0.1, -0.15 }
                    uvTransformCenterMult: vec2 = { 0.5, 0.3 }
                    ParticleIntegratedUvRotateMult: embed = IntegratedValueFloat {
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                        constantValue: f32 = 0.1
                    }
                    uvScrollAlphaMult: flag = false
                    TextureMultFilpU: flag = true
                    uvScrollClampMult: flag = true
                    flexBirthUVScrollRateMult: pointer = FlexValueVector2 {
                        mValue: embed = ValueVector2 {
                            constantValue: vec2 = { 1, 1 }
                            dynamics: pointer = VfxAnimatedVector2fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 0.0343, 0.0686 }
                                values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                            }
                        }
                        mFlexID: u32 = 1
                    }
                }
                colorLookUpTypeY: u8 = 3
                0xcb13aff1: f32 = -35
                lifetime: option[f32] = 1
                disableBackfaceCull: bool = true
                texAddressModeBase: u8 = 2
                uvRotation: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                childParticleSetDefinition: pointer = VfxChildParticleSetDefinitionData {
                    childrenIdentifiers: list[embed] = {
                        VfxChildIdentifier {
                            Effect: link = "Maps/Particles/TFT/Set14/Lux/Lux_idle_Level1_02"
                            effectKey: hash = "TFT_AprilFool_Props_Skin01_TFT_AprilFool_Win_VFX04_Trail"
                        }
                    }
                    boneToSpawnAt: list[string] = { "C_Buffbone_Glb_RArm_Loc", "Butterfly_Root", "Root" }
                    ParentInheritanceDefinition: pointer = VfxParentInheritanceParams {
                        Mode: u8 = 24
                        RelativeOffset: embed = ValueVector3 {
                            constantValue: vec3 = { 1.002, 1, 1 }
                            dynamics: pointer = VfxAnimatedVector3fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 1, 0.5 }
                                values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                            }
                        }
                    }
                    childEmitOnDeath: bool = true
                    childrenProbability: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                disabled: bool = true
                birthUvScrollRate: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                uvScale: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                birthUvRotateRate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                emitterLinger: option[f32] = 1
                uvParallaxScale: f32 = 1
                particleUVRotateRate: embed = IntegratedValueFloat {
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                    constantValue: f32 = 0.1
                }
                stencilRef: u8 = 7
                birthOrbitalVelocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                rotation0: embed = IntegratedValueVector3 {
                    constantValue: vec3 = { 0, -30, 0 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                birthUVOffset: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                particleUVScrollRate: embed = IntegratedValueVector2 {
                    constantValue: vec2 = { 0, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                velocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                uvMode: u8 = 1
                modulationFactor: vec4 = { 1, 1, 1, 0.22 }
                timeBeforeFirstEmission: f32 = 1.3
                WriteAlphaOnly: flag = true
                hasPostRotateOrientation: flag = true
                distortionDefinition: pointer = VfxDistortionDefinitionData {
                    distortion: f32 = 0.001
                    distortionMode: u8 = 3
                    normalMapTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/Level7_Lux_Lightidle_vfx_08_.tex"
                }
                acceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                particleLingerType: u8 = 1
                Linger: pointer = VfxLingerDefinitionData {
                    UseLingerScale: flag = true
                    LingerScale: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseSeparateLingerColor: flag = true
                    SeparateLingerColor: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    UseKeyedLingerAcceleration: flag = true
                    UseKeyedLingerVelocity: flag = true
                    KeyedLingerVelocity: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseLingerRotation: flag = true
                    LingerRotation: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseKeyedLingerDrag: flag = true
                    KeyedLingerAcceleration: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                particleIsLocalOrientation: flag = true
                Filtering: pointer = VfxEmitterFiltering {
                    keywordsExcluded: list[string] = { "ClericSoraka", "PaxSona", "Aatroxskin01" }
                    spectatorPolicy: u8 = 1
                    censorPolicy: u8 = 1
                    keywordsRequired: list[string] = { "MakerViktor" }
                }
                FlexShapeDefinition: pointer = VfxFlexShapeDefinitionData {
                    scaleBirthScaleByBoundObjectSize: f32 = 0.006
                    scaleEmitOffsetByBoundObjectSize: f32 = 0.005
                    scaleEmitOffsetByBoundObjectHeight: f32 = 0.005
                    ScaleBirthTranslationByBoundObjectSize: f32 = 0.005
                    scaleBirthScaleByBoundObjectHeight: f32 = 0.005
                    scaleBirthScaleByBoundObjectRadius: f32 = 0.005
                    scaleEmitOffsetByBoundObjectRadius: f32 = 0.005
                    flexScaleEmitOffset: pointer = FlexTypeFloat {
                        mFlexID: u32 = 1
                        mValue: f32 = 0.1
                    }
                    flexBirthTranslation: pointer = FlexValueVector3 {
                        mFlexID: u32 = 1
                        mValue: embed = ValueVector3 {
                            constantValue: vec3 = { 1.002, 1, 1 }
                            dynamics: pointer = VfxAnimatedVector3fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 1, 0.5 }
                                values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                            }
                        }
                    }
                }
                uvScrollClamp: flag = true
                colorLookUpScales: vec2 = { 1, 0.5 }
                colorLookUpOffsets: vec2 = { 0, 0.5 }
                scaleOverride: vec3 = { 18, 18, 18 }
                translationOverride: vec3 = { 0, -6000, 0 }
                useNavmeshMask: flag = true
                frameRate: f32 = 1
                birthFrameRate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                birthAcceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                startFrame: u16 = 1
                uvTransformCenter: vec2 = { 1, 1 }
                colorRenderFlags: u8 = 1
                rotationOverride: vec3 = { 0, 90, 0 }
                directionVelocityMinScale: f32 = 1.3
                doesCastShadow: flag = true
                Period: option[f32] = 2
                timeActiveDuringPeriod: option[f32] = 1
                TextureFlipV: flag = true
                HasVariableStartTime: flag = true
                Audio: pointer = VfxEmitterAudio {
                    SoundPersistent: string = "Play_sfx_tft_goldmineskin46_interest_click_away"
                }
                useEmissionMeshNormalForBirth: flag = false
                isFollowingTerrain: flag = true
                colorLookUpTypeX: u8 = 3
                paletteDefinition: pointer = VfxPaletteDefinitionData {
                    paletteTexture: string = "ASSETS/Maps/Particles/TFT/TFT_Glb_Gradient.tex"
                    paletteCount: i32 = 16
                    paletteSelector: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    palleteSrcMixColor: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    PaletteUAnimationCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    PaletteTextureAddressMode: u8 = 2
                    PaletteVAnimationCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                postRotateOrientationAxis: vec3 = { 0, 0, 45 }
                rateByVelocityFunction: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                emitterUvScrollRate: vec2 = { 0.2, 0 }
                emissionMeshScale: f32 = 0
                censorModulateValue: vec4 = { 0.3, 2, 2, 1 }
                drag: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                MaximumRateByVelocity: option[f32] = 8
                IsEmitterSpace: flag = true
                birthRotationalAcceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                colorblindVisibility: u8 = 1
                emissionMeshName: string = "ASSETS/Maps/Particles/TFT/Set17_Observatory/Observatory_Bg_Circle_Right_Mesh.scb"
                emissionSurfaceDefinition: pointer = VfxEmissionSurfaceData {}
                StencilReferenceId: hash = 0x0d0be728
                0xd1ee8634: flag = true
                flexScaleBirthScale: pointer = FlexTypeFloat {
                    mFlexID: u32 = 1
                    mValue: f32 = 0.1
                }
                FlexInstanceScale: pointer = FlexTypeFloat {
                    mFlexID: u32 = 1
                    mValue: f32 = 0.1
                }
                isTexturePixelated: bool = true
                ChanceToNotExist: f32 = 0.2
                TextureFlipU: flag = true
                materialOverrideDefinitions: list[embed] = {
                    VfxMaterialOverrideDefinitionData {
                        baseTexture: file = 0x8f1bdad93222d028
                        subMeshName: option[string] = "Body"
                        Material: link = "Characters/AurelionSol/Skins/Skin11/Materials/HKG_Body_Translusent_Mat_inst"
                        overrideBlendMode: u32 = 2
                        priority: i32 = 50
                        transitionTexture: file = 0x07ff117cacd92f75
                        transitionSource: u32 = 1
                    }
                }
                sliceTechniqueRange: f32 = 0.2
                SortEmittersByPos: flag = true
                flexBirthUVOffset: pointer = FlexValueVector2 {
                    mValue: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    mFlexID: u32 = 1
                }
                ParticlesShareRandomValue: flag = true
                CustomMaterial: pointer = VfxMaterialDefinitionData {
                    Material: link = "Maps/Shipping/Map22/Traits/Set16/Materials/TFT16_Trait_Freljord_FrozenStatue_baseMat_Inst"
                    materialDrivers: map[string,pointer] = {
                        "GradientBias" = 0xfbef6376 {
                            graph: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                        "LayerTint01" = VfxColorOverLifeMaterialDriver {
                            Frequency: u8 = 1
                            colors: embed = VfxAnimatedColorVariableData {
                                times: list[f32] = { 0, 0.2, 1 }
                                values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                            }
                        }
                        "Alpha" = VfxFloatOverLifeMaterialDriver {
                            Frequency: u8 = 1
                            graph: embed = VfxAnimatedFloatVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 0.2, 1 }
                                values: list[f32] = { 2, 1, 7 }
                            }
                        }
                    }
                }
                LegacySimple: pointer = VfxEmitterLegacySimple {
                    birthScale: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    Scale: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthRotation: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthRotationalVelocity: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                flexRate: pointer = FlexValueFloat {}
                offsetLifeScalingSymmetryMode: u8 = 4
                offsetLifetimeScaling: vec3 = { 0, 0, -1 }
                flexBirthRotationalVelocity0: pointer = FlexValueVector3 {
                    mFlexID: u32 = 1
                    mValue: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                renderPhaseOverride: u8 = 0
                flexParticleLifetime: pointer = FlexValueFloat {}
                flexBirthVelocity: pointer = FlexValueVector3 {
                    mFlexID: u32 = 1
                    mValue: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                flexBirthUVScrollRate: pointer = FlexValueVector2 {
                    mValue: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    mFlexID: u32 = 1
                }
            }
        }
        visibilityRadius: f32 = 12000
        particleName: string = "TFT_Set10_Carousel_Light_8"
        particlePath: string = "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8"
        flags: u16 = 197
        objectPath: hash = "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8"
        buildUpTime: f32 = 6
        drawingLayer: u8 = 1
        soundPersistentDefault: string = "Play_sfx_tft_arena_clickable"
        hudAnchorPositionFromWorldProjection: bool = false
        Transform: mtx44 = { /* mat4 */ }
        scaleDynamicallyWithAttachedBone: bool = true
        soundOnCreateDefault: string = "Play_sfx_tft_env_set10_kda_round_victory_train"
        mEyeCandy: bool = true
        overrideScaleCap: option[f32] = -1
        assetRemappingTable: list[embed] = {
            VfxAssetRemap {
                type: u32 = 1
                oldAsset: file = 0x2ef0b756875d92fb
                newAsset: string = "ASSETS/Maps/Particles/TFT/Set16/common_Smoke_Clouds_2x2_colorblind.tex"
            }
        }
        mIsPoseAfterimage: bool = true
        0x9836cd87: u8 = 7
        voiceOverOnCreateDefault: string = "Play_sfx_tft_Gromp_BasicAttack_cast"
        hudLayerDimension: f32 = 960
        selfIllumination: f32 = 1
        materialOverrideDefinitions: list[embed] = {
            VfxMaterialOverrideDefinitionData {
                baseTexture: file = 0x8f1bdad93222d028
                subMeshName: option[string] = "Body"
                Material: link = "Characters/AurelionSol/Skins/Skin11/Materials/HKG_Body_Translusent_Mat_inst"
                overrideBlendMode: u32 = 2
                priority: i32 = 50
                transitionTexture: file = 0x07ff117cacd92f75
                transitionSource: u32 = 1
            }
        }
    }
    "Maps/Particles/TFT/Set14/Lux/Lux_idle_Level1_03" = VfxSystemDefinitionData {
        complexEmitterDefinitionData: list[pointer] = {
            VfxEmitterDefinitionData {
                rate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                particleLifetime: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                emitterName: string = "yingxiang4"
                # primitive: pointer variants seen: VfxPrimitiveAttachedMesh, VfxPrimitiveMesh, VfxPrimitiveRay, VfxPrimitiveArbitraryQuad, VfxPrimitiveCameraTrail, VfxPrimitiveArbitraryTrail, VfxPrimitiveNonRenderable, VfxPrimitiveBeam, VfxPrimitivePlanarProjection, VfxPrimitiveCameraSegmentBeam, VfxPrimitiveCameraUnitQuad
                primitive: pointer = VfxPrimitiveAttachedMesh {
                    mMesh: embed = VfxMeshDefinitionData {
                        mLockMeshToAttachment: bool = true
                        mSubmeshesToDraw: list[hash] = { "ElectronicOrgan_C", "Home", "HomeCap" }
                        mSimpleMeshName: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT_ArenaSkin_CafeCuties_Sky_Mesh.scb"
                        mMeshName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.skn"
                        mMeshSkeletonName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.skl"
                        mAnimationName: string = "ASSETS/Maps/Particles/TFT/Set9_LandmarksOfRuneterra/TFT_Butterfly_Fly.anm"
                        mSubmeshesToDrawAlways: list[hash] = { "LotusLeaf_A", "LotusLeaf_B", "LotusLeaf_C" }
                    }
                    UseAvatarSpecificSubmeshMask: bool = true
                    AlignPitchToCamera: bool = true
                    AlignYawToCamera: bool = true
                }
                blendMode: u8 = 4
                Color: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                    }
                    constantValue: vec4 = { 0, 0, 0, 1 }
                }
                pass: i16 = 11
                alphaRef: u8 = 0
                depthBiasFactors: vec2 = { -1, -2 }
                miscRenderFlags: u8 = 1
                isUniformScale: flag = true
                birthScale0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                texture: string = "ASSETS/Characters/TFT_Set10Carousel_Props/Skins/Set10/Particles/TFT_Set10_Crousel_BackGround_Alpha57.tex"
                bindWeight: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                birthColor: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                    }
                    constantValue: vec4 = { 0, 0, 0, 1 }
                }
                reflectionDefinition: pointer = VfxReflectionDefinitionData {
                    Fresnel: f32 = 0.02
                    fresnelColor: vec4 = { 0, 0.8715, 0.8988, 1 }
                    reflectionFresnelColor: vec4 = { 1, 1, 1, 0.62 }
                    reflectionMapTexture: string = "ASSETS/Shared/Particles/Generic_White_Cubemap.dds"
                    reflectionOpacityDirect: f32 = -1
                    reflectionOpacityGlancing: f32 = 0.1
                    reflectionFresnel: f32 = 0.15
                }
                isSingleParticle: flag = true
                meshRenderFlags: u8 = 0
                stencilMode: u8 = 2
                isGroundLayer: flag = true
                # SpawnShape: pointer variants seen: VfxShapeBox, VfxShapeLegacy, VfxShapeCylinder, VfxShapeSphere
                SpawnShape: pointer = VfxShapeBox {
                    flags: u8 = 1
                    Size: vec3 = { 200, 25, 300 }
                }
                falloffTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT5_PoolParty_DefaultFalloff.tex"
                particleColorTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/color-hold.tex"
                isRandomStartFrame: flag = true
                isRotationEnabled: flag = true
                birthRotation0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                scale0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                numFrames: u16 = 4
                texDiv: vec2 = { 4, 1 }
                particleLinger: option[f32] = 5
                EmitterPosition: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                fieldCollectionDefinition: pointer = VfxFieldCollectionDefinitionData {
                    fieldNoiseDefinitions: list[embed] = {
                        VfxFieldNoiseDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            Frequency: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            velocityDelta: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            axisFraction: vec3 = { 1, 1, 1 }
                        }
                    }
                    fieldAttractionDefinitions: list[embed] = {
                        VfxFieldAttractionDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            acceleration: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                    }
                    fieldAccelerationDefinitions: list[embed] = {
                        VfxFieldAccelerationDefinitionData {
                            acceleration: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            isLocalSpace: bool = false
                        }
                    }
                    fieldDragDefinitions: list[embed] = {
                        VfxFieldDragDefinitionData {
                            Position: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            radius: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                            strength: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                    }
                    fieldOrbitalDefinitions: list[embed] = {
                        VfxFieldOrbitalDefinitionData {
                            direction: embed = ValueVector3 {
                                constantValue: vec3 = { 1.002, 1, 1 }
                                dynamics: pointer = VfxAnimatedVector3fVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 1, 0.5 }
                                    values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                                }
                            }
                            isLocalSpace: bool = false
                        }
                    }
                }
                importance: u8 = 3
                birthVelocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                birthDrag: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                worldAcceleration: embed = IntegratedValueVector3 {
                    constantValue: vec3 = { 0, -30, 0 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                softParticleParams: pointer = VfxSoftParticleDefinitionData {
                    deltaIn: f32 = 55
                    deltaOut: f32 = 20
                    beginIn: f32 = 1
                    0x3bf176bc: u8 = 2
                    beginOut: f32 = 1
                }
                alphaErosionDefinition: pointer = VfxAlphaErosionDefinitionData {
                    erosionDriveCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    erosionFeatherIn: f32 = 0.15
                    erosionFeatherOut: f32 = 0.5
                    erosionSliceWidth: f32 = 1
                    erosionMapName: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/TFT12_Senna_Base_SmokeErode.tex"
                    erosionMapChannelMixer: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    erosionMapAddressMode: u8 = 0
                    UseLingerErosionDriveCurve: bool = true
                    LingerErosionDriveCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    erosionDriveSource: u8 = 1
                }
                isDirectionOriented: flag = true
                birthRotationalVelocity0: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                isLocalOrientation: flag = false
                directionVelocityScale: f32 = 0.01
                textureMult: pointer = VfxTextureMultDefinitionData {
                    textureMult: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/PetPenguKnight_Set5Up_Shimmer.tex"
                    birthUvScrollRateMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    texAddressModeMult: u8 = 2
                    UvRotationMult: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    uvScaleMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    birthUvRotateRateMult: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthUVOffsetMult: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    texDivMult: vec2 = { 2, 2 }
                    ParticleIntegratedUvScrollMult: embed = IntegratedValueVector2 {
                        constantValue: vec2 = { 0, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    TextureMultFilpV: flag = true
                    emitterUvScrollRateMult: vec2 = { 0.1, -0.15 }
                    uvTransformCenterMult: vec2 = { 0.5, 0.3 }
                    ParticleIntegratedUvRotateMult: embed = IntegratedValueFloat {
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                        constantValue: f32 = 0.1
                    }
                    uvScrollAlphaMult: flag = false
                    TextureMultFilpU: flag = true
                    uvScrollClampMult: flag = true
                    flexBirthUVScrollRateMult: pointer = FlexValueVector2 {
                        mValue: embed = ValueVector2 {
                            constantValue: vec2 = { 1, 1 }
                            dynamics: pointer = VfxAnimatedVector2fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 0.0343, 0.0686 }
                                values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                            }
                        }
                        mFlexID: u32 = 1
                    }
                }
                colorLookUpTypeY: u8 = 3
                0xcb13aff1: f32 = -35
                lifetime: option[f32] = 1
                disableBackfaceCull: bool = true
                texAddressModeBase: u8 = 2
                uvRotation: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                childParticleSetDefinition: pointer = VfxChildParticleSetDefinitionData {
                    childrenIdentifiers: list[embed] = {
                        VfxChildIdentifier {
                            Effect: link = "Maps/Particles/TFT/Set14/Lux/Lux_idle_Level1_02"
                            effectKey: hash = "TFT_AprilFool_Props_Skin01_TFT_AprilFool_Win_VFX04_Trail"
                        }
                    }
                    boneToSpawnAt: list[string] = { "C_Buffbone_Glb_RArm_Loc", "Butterfly_Root", "Root" }
                    ParentInheritanceDefinition: pointer = VfxParentInheritanceParams {
                        Mode: u8 = 24
                        RelativeOffset: embed = ValueVector3 {
                            constantValue: vec3 = { 1.002, 1, 1 }
                            dynamics: pointer = VfxAnimatedVector3fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 1, 0.5 }
                                values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                            }
                        }
                    }
                    childEmitOnDeath: bool = true
                    childrenProbability: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                disabled: bool = true
                birthUvScrollRate: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                uvScale: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                birthUvRotateRate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                emitterLinger: option[f32] = 1
                uvParallaxScale: f32 = 1
                particleUVRotateRate: embed = IntegratedValueFloat {
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                    constantValue: f32 = 0.1
                }
                stencilRef: u8 = 7
                birthOrbitalVelocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                rotation0: embed = IntegratedValueVector3 {
                    constantValue: vec3 = { 0, -30, 0 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                birthUVOffset: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                particleUVScrollRate: embed = IntegratedValueVector2 {
                    constantValue: vec2 = { 0, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                velocity: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                uvMode: u8 = 1
                modulationFactor: vec4 = { 1, 1, 1, 0.22 }
                timeBeforeFirstEmission: f32 = 1.3
                WriteAlphaOnly: flag = true
                hasPostRotateOrientation: flag = true
                distortionDefinition: pointer = VfxDistortionDefinitionData {
                    distortion: f32 = 0.001
                    distortionMode: u8 = 3
                    normalMapTexture: string = "ASSETS/Maps/Particles/TFT/Set14_Lux/Level7_Lux_Lightidle_vfx_08_.tex"
                }
                acceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                particleLingerType: u8 = 1
                Linger: pointer = VfxLingerDefinitionData {
                    UseLingerScale: flag = true
                    LingerScale: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseSeparateLingerColor: flag = true
                    SeparateLingerColor: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    UseKeyedLingerAcceleration: flag = true
                    UseKeyedLingerVelocity: flag = true
                    KeyedLingerVelocity: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseLingerRotation: flag = true
                    LingerRotation: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    UseKeyedLingerDrag: flag = true
                    KeyedLingerAcceleration: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                particleIsLocalOrientation: flag = true
                Filtering: pointer = VfxEmitterFiltering {
                    keywordsExcluded: list[string] = { "ClericSoraka", "PaxSona", "Aatroxskin01" }
                    spectatorPolicy: u8 = 1
                    censorPolicy: u8 = 1
                    keywordsRequired: list[string] = { "MakerViktor" }
                }
                FlexShapeDefinition: pointer = VfxFlexShapeDefinitionData {
                    scaleBirthScaleByBoundObjectSize: f32 = 0.006
                    scaleEmitOffsetByBoundObjectSize: f32 = 0.005
                    scaleEmitOffsetByBoundObjectHeight: f32 = 0.005
                    ScaleBirthTranslationByBoundObjectSize: f32 = 0.005
                    scaleBirthScaleByBoundObjectHeight: f32 = 0.005
                    scaleBirthScaleByBoundObjectRadius: f32 = 0.005
                    scaleEmitOffsetByBoundObjectRadius: f32 = 0.005
                    flexScaleEmitOffset: pointer = FlexTypeFloat {
                        mFlexID: u32 = 1
                        mValue: f32 = 0.1
                    }
                    flexBirthTranslation: pointer = FlexValueVector3 {
                        mFlexID: u32 = 1
                        mValue: embed = ValueVector3 {
                            constantValue: vec3 = { 1.002, 1, 1 }
                            dynamics: pointer = VfxAnimatedVector3fVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 1, 0.5 }
                                values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                            }
                        }
                    }
                }
                uvScrollClamp: flag = true
                colorLookUpScales: vec2 = { 1, 0.5 }
                colorLookUpOffsets: vec2 = { 0, 0.5 }
                scaleOverride: vec3 = { 18, 18, 18 }
                translationOverride: vec3 = { 0, -6000, 0 }
                useNavmeshMask: flag = true
                frameRate: f32 = 1
                birthFrameRate: embed = ValueFloat {
                    constantValue: f32 = 2
                    dynamics: pointer = VfxAnimatedFloatVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.2, 1 }
                        values: list[f32] = { 2, 1, 7 }
                    }
                }
                birthAcceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                startFrame: u16 = 1
                uvTransformCenter: vec2 = { 1, 1 }
                colorRenderFlags: u8 = 1
                rotationOverride: vec3 = { 0, 90, 0 }
                directionVelocityMinScale: f32 = 1.3
                doesCastShadow: flag = true
                Period: option[f32] = 2
                timeActiveDuringPeriod: option[f32] = 1
                TextureFlipV: flag = true
                HasVariableStartTime: flag = true
                Audio: pointer = VfxEmitterAudio {
                    SoundPersistent: string = "Play_sfx_tft_goldmineskin46_interest_click_away"
                }
                useEmissionMeshNormalForBirth: flag = false
                isFollowingTerrain: flag = true
                colorLookUpTypeX: u8 = 3
                paletteDefinition: pointer = VfxPaletteDefinitionData {
                    paletteTexture: string = "ASSETS/Maps/Particles/TFT/TFT_Glb_Gradient.tex"
                    paletteCount: i32 = 16
                    paletteSelector: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                    palleteSrcMixColor: embed = ValueColor {
                        dynamics: pointer = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                        constantValue: vec4 = { 0, 0, 0, 1 }
                    }
                    PaletteUAnimationCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    PaletteTextureAddressMode: u8 = 2
                    PaletteVAnimationCurve: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                postRotateOrientationAxis: vec3 = { 0, 0, 45 }
                rateByVelocityFunction: embed = ValueVector2 {
                    constantValue: vec2 = { 1, 1 }
                    dynamics: pointer = VfxAnimatedVector2fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 0.0343, 0.0686 }
                        values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                    }
                }
                emitterUvScrollRate: vec2 = { 0.2, 0 }
                emissionMeshScale: f32 = 0
                censorModulateValue: vec4 = { 0.3, 2, 2, 1 }
                drag: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                MaximumRateByVelocity: option[f32] = 8
                IsEmitterSpace: flag = true
                birthRotationalAcceleration: embed = ValueVector3 {
                    constantValue: vec3 = { 1.002, 1, 1 }
                    dynamics: pointer = VfxAnimatedVector3fVariableData {
                        probabilityTables: list[pointer] = {
                            VfxProbabilityTableData {
                                keyTimes: list[f32] = { 0, 1, 0.8 }
                                keyValues: list[f32] = { 0.5, 1, 0.2 }
                            }
                        }
                        times: list[f32] = { 0, 1, 0.5 }
                        values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                    }
                }
                colorblindVisibility: u8 = 1
                emissionMeshName: string = "ASSETS/Maps/Particles/TFT/Set17_Observatory/Observatory_Bg_Circle_Right_Mesh.scb"
                emissionSurfaceDefinition: pointer = VfxEmissionSurfaceData {}
                StencilReferenceId: hash = 0x0d0be728
                0xd1ee8634: flag = true
                flexScaleBirthScale: pointer = FlexTypeFloat {
                    mFlexID: u32 = 1
                    mValue: f32 = 0.1
                }
                FlexInstanceScale: pointer = FlexTypeFloat {
                    mFlexID: u32 = 1
                    mValue: f32 = 0.1
                }
                isTexturePixelated: bool = true
                ChanceToNotExist: f32 = 0.2
                TextureFlipU: flag = true
                materialOverrideDefinitions: list[embed] = {
                    VfxMaterialOverrideDefinitionData {
                        baseTexture: file = 0x8f1bdad93222d028
                        subMeshName: option[string] = "Body"
                        Material: link = "Characters/AurelionSol/Skins/Skin11/Materials/HKG_Body_Translusent_Mat_inst"
                        overrideBlendMode: u32 = 2
                        priority: i32 = 50
                        transitionTexture: file = 0x07ff117cacd92f75
                        transitionSource: u32 = 1
                    }
                }
                sliceTechniqueRange: f32 = 0.2
                SortEmittersByPos: flag = true
                flexBirthUVOffset: pointer = FlexValueVector2 {
                    mValue: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    mFlexID: u32 = 1
                }
                ParticlesShareRandomValue: flag = true
                CustomMaterial: pointer = VfxMaterialDefinitionData {
                    Material: link = "Maps/Shipping/Map22/Traits/Set16/Materials/TFT16_Trait_Freljord_FrozenStatue_baseMat_Inst"
                    materialDrivers: map[string,pointer] = {
                        "GradientBias" = 0xfbef6376 {
                            graph: embed = ValueFloat {
                                constantValue: f32 = 2
                                dynamics: pointer = VfxAnimatedFloatVariableData {
                                    probabilityTables: list[pointer] = {
                                        VfxProbabilityTableData {
                                            keyTimes: list[f32] = { 0, 1, 0.8 }
                                            keyValues: list[f32] = { 0.5, 1, 0.2 }
                                        }
                                    }
                                    times: list[f32] = { 0, 0.2, 1 }
                                    values: list[f32] = { 2, 1, 7 }
                                }
                            }
                        }
                        "LayerTint01" = VfxColorOverLifeMaterialDriver {
                            Frequency: u8 = 1
                            colors: embed = VfxAnimatedColorVariableData {
                                times: list[f32] = { 0, 0.2, 1 }
                                values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                            }
                        }
                        "Alpha" = VfxFloatOverLifeMaterialDriver {
                            Frequency: u8 = 1
                            graph: embed = VfxAnimatedFloatVariableData {
                                probabilityTables: list[pointer] = {
                                    VfxProbabilityTableData {
                                        keyTimes: list[f32] = { 0, 1, 0.8 }
                                        keyValues: list[f32] = { 0.5, 1, 0.2 }
                                    }
                                }
                                times: list[f32] = { 0, 0.2, 1 }
                                values: list[f32] = { 2, 1, 7 }
                            }
                        }
                    }
                }
                LegacySimple: pointer = VfxEmitterLegacySimple {
                    birthScale: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    Scale: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthRotation: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                    birthRotationalVelocity: embed = ValueFloat {
                        constantValue: f32 = 2
                        dynamics: pointer = VfxAnimatedFloatVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[f32] = { 2, 1, 7 }
                        }
                    }
                }
                flexRate: pointer = FlexValueFloat {}
                offsetLifeScalingSymmetryMode: u8 = 4
                offsetLifetimeScaling: vec3 = { 0, 0, -1 }
                flexBirthRotationalVelocity0: pointer = FlexValueVector3 {
                    mFlexID: u32 = 1
                    mValue: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                renderPhaseOverride: u8 = 0
                flexParticleLifetime: pointer = FlexValueFloat {}
                flexBirthVelocity: pointer = FlexValueVector3 {
                    mFlexID: u32 = 1
                    mValue: embed = ValueVector3 {
                        constantValue: vec3 = { 1.002, 1, 1 }
                        dynamics: pointer = VfxAnimatedVector3fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 1, 0.5 }
                            values: list[vec3] = { { 200, 500, 0 }, { 1, 6, 0 }, { 3, 8, 0 } }
                        }
                    }
                }
                flexBirthUVScrollRate: pointer = FlexValueVector2 {
                    mValue: embed = ValueVector2 {
                        constantValue: vec2 = { 1, 1 }
                        dynamics: pointer = VfxAnimatedVector2fVariableData {
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                            times: list[f32] = { 0, 0.0343, 0.0686 }
                            values: list[vec2] = { { 0, 0.6 }, { 0, 1 }, { 0, 0.919 } }
                        }
                    }
                    mFlexID: u32 = 1
                }
            }
        }
        visibilityRadius: f32 = 12000
        particleName: string = "TFT_Set10_Carousel_Light_8"
        particlePath: string = "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8"
        flags: u16 = 197
        objectPath: hash = "Characters/TFT_Set10Carousel_Props/Skins/Skin8/Particles/TFT_Set10_Carousel_Light_8"
        buildUpTime: f32 = 6
        drawingLayer: u8 = 1
        soundPersistentDefault: string = "Play_sfx_tft_arena_clickable"
        hudAnchorPositionFromWorldProjection: bool = false
        Transform: mtx44 = { /* mat4 */ }
        scaleDynamicallyWithAttachedBone: bool = true
        soundOnCreateDefault: string = "Play_sfx_tft_env_set10_kda_round_victory_train"
        mEyeCandy: bool = true
        overrideScaleCap: option[f32] = -1
        assetRemappingTable: list[embed] = {
            VfxAssetRemap {
                type: u32 = 1
                oldAsset: file = 0x2ef0b756875d92fb
                newAsset: string = "ASSETS/Maps/Particles/TFT/Set16/common_Smoke_Clouds_2x2_colorblind.tex"
            }
        }
        mIsPoseAfterimage: bool = true
        0x9836cd87: u8 = 7
        voiceOverOnCreateDefault: string = "Play_sfx_tft_Gromp_BasicAttack_cast"
        hudLayerDimension: f32 = 960
        selfIllumination: f32 = 1
        materialOverrideDefinitions: list[embed] = {
            VfxMaterialOverrideDefinitionData {
                baseTexture: file = 0x8f1bdad93222d028
                subMeshName: option[string] = "Body"
                Material: link = "Characters/AurelionSol/Skins/Skin11/Materials/HKG_Body_Translusent_Mat_inst"
                overrideBlendMode: u32 = 2
                priority: i32 = 50
                transitionTexture: file = 0x07ff117cacd92f75
                transitionSource: u32 = 1
            }
        }
    }
    "Characters/TFT_BattleStadium_Props/CharacterRecords/Root" = TFTCharacterRecord {
        mCharacterName: string = "TFT_BattleStadium_Props"
        primaryAbilityResource: embed = AbilityResourceSlotInfo {
            arAllowMaxValueToBeOverridden: bool = true
            arType: u8 = 0
            0x726ee5cd: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0xc4ab3550: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0x452033bb: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
        }
        flags: u32 = 192
        mUsesAbilityPower: bool = false
        OmitFromCombatRecap: bool = true
        OmitFromMatchHistory: bool = true
        baseHPModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseStaticHPRegenModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        healthBarHeight: f32 = 200
        healthBarFullParallax: bool = true
        baseDamageModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseArmorModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        BaseMR: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        BaseCritChance: f32 = 0.25
        CritDamageMultiplier: f32 = 1.4
        baseMoveSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackRangeModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackSpeedRatioModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        basicAttack: embed = AttackSlotData {
            mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
            mAttackDelayCastOffsetPercent: option[f32] = 0.0595
            mAttackProbability: option[f32] = 0.5
        }
        critAttacks: list[embed] = {
            AttackSlotData {
                mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
                mAttackDelayCastOffsetPercent: option[f32] = 0.0595
                mAttackProbability: option[f32] = 0.5
            }
        }
        expGivenOnDeath: f32 = 0
        goldGivenOnDeath: f32 = 0
        spellNames: list[string] = { "TFTDebug_ShadowArmy_Carry1Spell", "", "TFTDebug_ShadowArmy_Tank3Spell" }
        Spells: list[link] = { "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell", 0x00000000, "Characters/TFTDebug_ShadowArmy_Tank3/Spells/TFTDebug_ShadowArmy_Tank3Spell" }
        selectionRadius: f32 = 150
        unitTagsString: string = "Champion"
        NumToCombine: u8 = 99
        CharacterRole: link = 0x34ed6daa
        mMoveInterval: f32 = -0.1
        mMoveProximity: f32 = 180
        mMoveRange: f32 = 500
        mMoveHeight: f32 = 0
        mShopData: link = "Maps/Shipping/Map22/Shop/TFTDebug_ShadowArmy_Carry1"
        mManaPerAttack: f32 = 5
        useableData: embed = useableData {
            flags: u32 = 11
            useHeroSpellName: string = "TFTBoardPoroClick"
            useSpellName: string = "TFTBoardPoroClick"
        }
        minimapIconOverride: string = "None"
        characterToolData: embed = characterToolData {
            description: string = "game_character_description_Poro"
            Sound: embed = ToolSoundData {
                Death: string = "Skeleton_Minion_Archer_Death.wav"
            }
            mapAIPresence: map[u32,embed] = {
                0 = ToolAiPresence {}
            }
            baseAttackSpeedBonus: f32 = 60
            AttackSpeed: f32 = 1.6
            classification: string = "Arcane"
            championId: i32 = 891
        }
        useRiotRelationships: bool = true
        ExtraAttacks: list[embed] = {
            AttackSlotData {
                mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
                mAttackDelayCastOffsetPercent: option[f32] = 0.0595
                mAttackProbability: option[f32] = 0.5
            }
        }
        passiveRange: f32 = 3
        selectionHeight: f32 = 100
        Tier: u8 = 4
        mInitialMana: f32 = 80
        MobileHealthBarHeightOverride: option[f32] = 150
    }
    "Characters/TFT_EnchantedForest_Props/CharacterRecords/Root" = TFTCharacterRecord {
        mCharacterName: string = "TFT_BattleStadium_Props"
        primaryAbilityResource: embed = AbilityResourceSlotInfo {
            arAllowMaxValueToBeOverridden: bool = true
            arType: u8 = 0
            0x726ee5cd: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0xc4ab3550: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0x452033bb: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
        }
        flags: u32 = 192
        mUsesAbilityPower: bool = false
        OmitFromCombatRecap: bool = true
        OmitFromMatchHistory: bool = true
        baseHPModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseStaticHPRegenModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        healthBarHeight: f32 = 200
        healthBarFullParallax: bool = true
        baseDamageModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseArmorModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        BaseMR: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        BaseCritChance: f32 = 0.25
        CritDamageMultiplier: f32 = 1.4
        baseMoveSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackRangeModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackSpeedRatioModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        basicAttack: embed = AttackSlotData {
            mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
            mAttackDelayCastOffsetPercent: option[f32] = 0.0595
            mAttackProbability: option[f32] = 0.5
        }
        critAttacks: list[embed] = {
            AttackSlotData {
                mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
                mAttackDelayCastOffsetPercent: option[f32] = 0.0595
                mAttackProbability: option[f32] = 0.5
            }
        }
        expGivenOnDeath: f32 = 0
        goldGivenOnDeath: f32 = 0
        spellNames: list[string] = { "TFTDebug_ShadowArmy_Carry1Spell", "", "TFTDebug_ShadowArmy_Tank3Spell" }
        Spells: list[link] = { "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell", 0x00000000, "Characters/TFTDebug_ShadowArmy_Tank3/Spells/TFTDebug_ShadowArmy_Tank3Spell" }
        selectionRadius: f32 = 150
        unitTagsString: string = "Champion"
        NumToCombine: u8 = 99
        CharacterRole: link = 0x34ed6daa
        mMoveInterval: f32 = -0.1
        mMoveProximity: f32 = 180
        mMoveRange: f32 = 500
        mMoveHeight: f32 = 0
        mShopData: link = "Maps/Shipping/Map22/Shop/TFTDebug_ShadowArmy_Carry1"
        mManaPerAttack: f32 = 5
        useableData: embed = useableData {
            flags: u32 = 11
            useHeroSpellName: string = "TFTBoardPoroClick"
            useSpellName: string = "TFTBoardPoroClick"
        }
        minimapIconOverride: string = "None"
        characterToolData: embed = characterToolData {
            description: string = "game_character_description_Poro"
            Sound: embed = ToolSoundData {
                Death: string = "Skeleton_Minion_Archer_Death.wav"
            }
            mapAIPresence: map[u32,embed] = {
                0 = ToolAiPresence {}
            }
            baseAttackSpeedBonus: f32 = 60
            AttackSpeed: f32 = 1.6
            classification: string = "Arcane"
            championId: i32 = 891
        }
        useRiotRelationships: bool = true
        ExtraAttacks: list[embed] = {
            AttackSlotData {
                mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
                mAttackDelayCastOffsetPercent: option[f32] = 0.0595
                mAttackProbability: option[f32] = 0.5
            }
        }
        passiveRange: f32 = 3
        selectionHeight: f32 = 100
        Tier: u8 = 4
        mInitialMana: f32 = 80
        MobileHealthBarHeightOverride: option[f32] = 150
    }
    "Characters/TFTDebug_ShadowArmy_Carry1/CharacterRecords/Root" = TFTCharacterRecord {
        mCharacterName: string = "TFT_BattleStadium_Props"
        primaryAbilityResource: embed = AbilityResourceSlotInfo {
            arAllowMaxValueToBeOverridden: bool = true
            arType: u8 = 0
            0x726ee5cd: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0xc4ab3550: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
            0x452033bb: embed = ModifiableFloat {
                BaseValue: f32 = 500
            }
        }
        flags: u32 = 192
        mUsesAbilityPower: bool = false
        OmitFromCombatRecap: bool = true
        OmitFromMatchHistory: bool = true
        baseHPModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseStaticHPRegenModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        healthBarHeight: f32 = 200
        healthBarFullParallax: bool = true
        baseDamageModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        baseArmorModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        BaseMR: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        BaseCritChance: f32 = 0.25
        CritDamageMultiplier: f32 = 1.4
        baseMoveSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackRangeModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackSpeedModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        attackSpeedRatioModifiable: embed = ModifiableFloat {
            BaseValue: f32 = 500
        }
        basicAttack: embed = AttackSlotData {
            mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
            mAttackDelayCastOffsetPercent: option[f32] = 0.0595
            mAttackProbability: option[f32] = 0.5
        }
        critAttacks: list[embed] = {
            AttackSlotData {
                mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
                mAttackDelayCastOffsetPercent: option[f32] = 0.0595
                mAttackProbability: option[f32] = 0.5
            }
        }
        expGivenOnDeath: f32 = 0
        goldGivenOnDeath: f32 = 0
        spellNames: list[string] = { "TFTDebug_ShadowArmy_Carry1Spell", "", "TFTDebug_ShadowArmy_Tank3Spell" }
        Spells: list[link] = { "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell", 0x00000000, "Characters/TFTDebug_ShadowArmy_Tank3/Spells/TFTDebug_ShadowArmy_Tank3Spell" }
        selectionRadius: f32 = 150
        unitTagsString: string = "Champion"
        NumToCombine: u8 = 99
        CharacterRole: link = 0x34ed6daa
        mMoveInterval: f32 = -0.1
        mMoveProximity: f32 = 180
        mMoveRange: f32 = 500
        mMoveHeight: f32 = 0
        mShopData: link = "Maps/Shipping/Map22/Shop/TFTDebug_ShadowArmy_Carry1"
        mManaPerAttack: f32 = 5
        useableData: embed = useableData {
            flags: u32 = 11
            useHeroSpellName: string = "TFTBoardPoroClick"
            useSpellName: string = "TFTBoardPoroClick"
        }
        minimapIconOverride: string = "None"
        characterToolData: embed = characterToolData {
            description: string = "game_character_description_Poro"
            Sound: embed = ToolSoundData {
                Death: string = "Skeleton_Minion_Archer_Death.wav"
            }
            mapAIPresence: map[u32,embed] = {
                0 = ToolAiPresence {}
            }
            baseAttackSpeedBonus: f32 = 60
            AttackSpeed: f32 = 1.6
            classification: string = "Arcane"
            championId: i32 = 891
        }
        useRiotRelationships: bool = true
        ExtraAttacks: list[embed] = {
            AttackSlotData {
                mAttackName: option[string] = "TFTDebug_ShadowArmy_Carry1BasicAttack"
                mAttackDelayCastOffsetPercent: option[f32] = 0.0595
                mAttackProbability: option[f32] = 0.5
            }
        }
        passiveRange: f32 = 3
        selectionHeight: f32 = 100
        Tier: u8 = 4
        mInitialMana: f32 = 80
        MobileHealthBarHeightOverride: option[f32] = 150
    }
    "Maps/KitPieces/TFT/Set14/Materials/Default/Level1_Lux_Stage_A_Mat" = StaticMaterialDef {
        name: hash = 0x947f841ebd24e096
        type: u8 = 0
        samplerValues: list2[embed] = {
            StaticMaterialShaderSamplerDef {
                TextureName: string = "DiffuseTexture"
                texturePath: file = 0xdd6da3996b0c24b0
                addressW: u32 = 1
                addressU: u32 = 1
                addressV: u32 = 1
                uncensoredTextures: map[hash,file] = {
                    0x811c9dc5 = 0xef46db3751d8e999
                    0x811c9dc5 = 0xef46db3751d8e999
                    0x811c9dc5 = 0xef46db3751d8e999
                }
                filterMin: u32 = 0
                filterMag: u32 = 0
            }
        }
        paramValues: list2[embed] = {
            StaticMaterialShaderParamDef {
                name: string = "TintColor"
                value: vec4 = { 0.5, 0.5, 0.5, 1 }
            }
        }
        shaderMacros: map[string,string] = {
            "DISABLE_SHADOWS" = "1"
            "NO_BAKED_LIGHTING" = "1"
            "NO_BAKED_LIGHTING" = "1"
        }
        techniques: list[embed] = {
            StaticMaterialTechniqueDef {
                name: string = "normal"
                passes: list[embed] = {
                    StaticMaterialPassDef {
                        shader: link = "Shaders/StaticMesh/DefaultEnv_Flat"
                        stencilEnable: bool = true
                        blendEnable: bool = true
                        stencilCompareFunc: u32 = 6
                        stencilMask: u32 = 255
                        srcColorBlendFactor: u32 = 6
                        dstColorBlendFactor: u32 = 7
                        cullEnable: bool = false
                        stencilReferenceVal: u8 = 7
                        stencilPassDepthPassOp: u32 = 5
                        writeMask: u32 = 63
                        depthEnable: bool = false
                        stencilFailOp: u32 = 2
                        stencilPassDepthFailOp: u32 = 2
                        PolygonDepthBiasEnable: bool = true
                        dstAlphaBlendFactor: u32 = 1
                        depthOffsetBias: f32 = -6
                        srcAlphaBlendFactor: u32 = 6
                        shaderMacros: map[string,string] = {
                            "NO_BAKED_LIGHTING" = "1"
                            "DISABLE_DEPTH_FOG" = "1"
                            "SKINNED_MATERIAL_ADDITIVE" = "1"
                        }
                        StencilReferenceId: hash = 0x3e5cc6c9
                        windingToCull: u32 = 0
                        paramValues: list[embed] = {
                            StaticMaterialShaderParamDef {
                                name: string = "TintColor"
                                value: vec4 = { 0.5, 0.5, 0.5, 1 }
                            }
                        }
                        depthCompareFunc: u32 = 0
                        depthOffsetSlope: f32 = 1
                    }
                }
            }
        }
        switches: list2[embed] = {
            StaticMaterialSwitchDef {
                name: string = "ALPHACLIP"
                on: bool = false
                group: string = "Billboard"
            }
        }
        childTechniques: list[embed] = {
            StaticMaterialChildTechniqueDef {
                name: string = "env_transition"
                parentName: string = "normal"
                shaderMacros: map[string,string] = {
                    "ENV_TRANSITION" = "1"
                    "ENV_TRANSITION" = "1"
                    "ENV_TRANSITION" = "1"
                }
            }
        }
        0xe251b20a: bool = false
        dynamicMaterial: pointer = DynamicMaterialDef {
            parameters: list[embed] = {
                DynamicMaterialParameterDef {
                    name: string = "Emissive_Color"
                    Enabled: bool = false
                    # driver: pointer variants seen: ColorGraphMaterialDriver, LerpMaterialDriver, GetMapPropFloatDynamicMaterialFloatDriver, SwitchMaterialDriver, BlendingSwitchMaterialDriver, FloatGraphMaterialDriver, PlayerPositionDynamicMaterialDriver, MinMaterialDriver, DistanceToPlayerMaterialFloatDriver, TimeMaterialDriver, NotMaterialDriver, TftPlayerPlacementDynamicMaterialFloatDriver
                    driver: pointer = ColorGraphMaterialDriver {
                        # driver: pointer variants seen: SineMaterialDriver, AnimationFractionDynamicMaterialFloatDriver
                        driver: pointer = SineMaterialDriver {
                            mDriver: pointer = TimeMaterialDriver {
                                LoopDuration: option[f32] = 24
                            }
                            mFrequency: f32 = 1.5
                            mScale: f32 = 0.35
                            mBias: f32 = 1.1
                        }
                        colors: embed = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                    }
                }
            }
            staticSwitch: pointer = DynamicMaterialStaticSwitch {
                name: string = "ENABLE_SHAKE"
                driver: pointer = IsDeadDynamicMaterialBoolDriver {}
            }
            textures: list[embed] = {
                DynamicMaterialTextureSwapDef {
                    name: string = "Diffuse_Texture"
                    Enabled: bool = false
                    options: list[embed] = {
                        DynamicMaterialTextureSwapOption {
                            # driver: pointer variants seen: DelayedBoolMaterialDriver, HasBuffDynamicMaterialBoolDriver, IsAnimationPlayingDynamicMaterialBoolDriver
                            driver: pointer = DelayedBoolMaterialDriver {
                                # mBoolDriver: pointer variants seen: IsAnimationPlayingDynamicMaterialBoolDriver, HasBuffDynamicMaterialBoolDriver, GetMapPropBoolDynamicMaterialBoolDriver
                                mBoolDriver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                                    mAnimationNames: list[hash] = { 0xf318e52f, "Idle_Off1", 0xd7db7dde }
                                }
                                mDelayOn: f32 = 0.6
                                mDelayOff: f32 = 1.5
                            }
                            TextureName: file = 0x8757daa1fe20732b
                        }
                    }
                }
            }
        }
    }
    "Maps/KitPieces/TFT/Set14/Materials/Default/Level1_Lux_Railings_A_Mat" = StaticMaterialDef {
        name: hash = 0x947f841ebd24e096
        type: u8 = 0
        samplerValues: list2[embed] = {
            StaticMaterialShaderSamplerDef {
                TextureName: string = "DiffuseTexture"
                texturePath: file = 0xdd6da3996b0c24b0
                addressW: u32 = 1
                addressU: u32 = 1
                addressV: u32 = 1
                uncensoredTextures: map[hash,file] = {
                    0x811c9dc5 = 0xef46db3751d8e999
                    0x811c9dc5 = 0xef46db3751d8e999
                    0x811c9dc5 = 0xef46db3751d8e999
                }
                filterMin: u32 = 0
                filterMag: u32 = 0
            }
        }
        paramValues: list2[embed] = {
            StaticMaterialShaderParamDef {
                name: string = "TintColor"
                value: vec4 = { 0.5, 0.5, 0.5, 1 }
            }
        }
        shaderMacros: map[string,string] = {
            "DISABLE_SHADOWS" = "1"
            "NO_BAKED_LIGHTING" = "1"
            "NO_BAKED_LIGHTING" = "1"
        }
        techniques: list[embed] = {
            StaticMaterialTechniqueDef {
                name: string = "normal"
                passes: list[embed] = {
                    StaticMaterialPassDef {
                        shader: link = "Shaders/StaticMesh/DefaultEnv_Flat"
                        stencilEnable: bool = true
                        blendEnable: bool = true
                        stencilCompareFunc: u32 = 6
                        stencilMask: u32 = 255
                        srcColorBlendFactor: u32 = 6
                        dstColorBlendFactor: u32 = 7
                        cullEnable: bool = false
                        stencilReferenceVal: u8 = 7
                        stencilPassDepthPassOp: u32 = 5
                        writeMask: u32 = 63
                        depthEnable: bool = false
                        stencilFailOp: u32 = 2
                        stencilPassDepthFailOp: u32 = 2
                        PolygonDepthBiasEnable: bool = true
                        dstAlphaBlendFactor: u32 = 1
                        depthOffsetBias: f32 = -6
                        srcAlphaBlendFactor: u32 = 6
                        shaderMacros: map[string,string] = {
                            "NO_BAKED_LIGHTING" = "1"
                            "DISABLE_DEPTH_FOG" = "1"
                            "SKINNED_MATERIAL_ADDITIVE" = "1"
                        }
                        StencilReferenceId: hash = 0x3e5cc6c9
                        windingToCull: u32 = 0
                        paramValues: list[embed] = {
                            StaticMaterialShaderParamDef {
                                name: string = "TintColor"
                                value: vec4 = { 0.5, 0.5, 0.5, 1 }
                            }
                        }
                        depthCompareFunc: u32 = 0
                        depthOffsetSlope: f32 = 1
                    }
                }
            }
        }
        switches: list2[embed] = {
            StaticMaterialSwitchDef {
                name: string = "ALPHACLIP"
                on: bool = false
                group: string = "Billboard"
            }
        }
        childTechniques: list[embed] = {
            StaticMaterialChildTechniqueDef {
                name: string = "env_transition"
                parentName: string = "normal"
                shaderMacros: map[string,string] = {
                    "ENV_TRANSITION" = "1"
                    "ENV_TRANSITION" = "1"
                    "ENV_TRANSITION" = "1"
                }
            }
        }
        0xe251b20a: bool = false
        dynamicMaterial: pointer = DynamicMaterialDef {
            parameters: list[embed] = {
                DynamicMaterialParameterDef {
                    name: string = "Emissive_Color"
                    Enabled: bool = false
                    # driver: pointer variants seen: ColorGraphMaterialDriver, LerpMaterialDriver, GetMapPropFloatDynamicMaterialFloatDriver, SwitchMaterialDriver, BlendingSwitchMaterialDriver, FloatGraphMaterialDriver, PlayerPositionDynamicMaterialDriver, MinMaterialDriver, DistanceToPlayerMaterialFloatDriver, TimeMaterialDriver, NotMaterialDriver, TftPlayerPlacementDynamicMaterialFloatDriver
                    driver: pointer = ColorGraphMaterialDriver {
                        # driver: pointer variants seen: SineMaterialDriver, AnimationFractionDynamicMaterialFloatDriver
                        driver: pointer = SineMaterialDriver {
                            mDriver: pointer = TimeMaterialDriver {
                                LoopDuration: option[f32] = 24
                            }
                            mFrequency: f32 = 1.5
                            mScale: f32 = 0.35
                            mBias: f32 = 1.1
                        }
                        colors: embed = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                    }
                }
            }
            staticSwitch: pointer = DynamicMaterialStaticSwitch {
                name: string = "ENABLE_SHAKE"
                driver: pointer = IsDeadDynamicMaterialBoolDriver {}
            }
            textures: list[embed] = {
                DynamicMaterialTextureSwapDef {
                    name: string = "Diffuse_Texture"
                    Enabled: bool = false
                    options: list[embed] = {
                        DynamicMaterialTextureSwapOption {
                            # driver: pointer variants seen: DelayedBoolMaterialDriver, HasBuffDynamicMaterialBoolDriver, IsAnimationPlayingDynamicMaterialBoolDriver
                            driver: pointer = DelayedBoolMaterialDriver {
                                # mBoolDriver: pointer variants seen: IsAnimationPlayingDynamicMaterialBoolDriver, HasBuffDynamicMaterialBoolDriver, GetMapPropBoolDynamicMaterialBoolDriver
                                mBoolDriver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                                    mAnimationNames: list[hash] = { 0xf318e52f, "Idle_Off1", 0xd7db7dde }
                                }
                                mDelayOn: f32 = 0.6
                                mDelayOff: f32 = 1.5
                            }
                            TextureName: file = 0x8757daa1fe20732b
                        }
                    }
                }
            }
        }
    }
    "Maps/KitPieces/TFT/Set14/Materials/Default/Level7_Lux_Glass_A_Mat" = StaticMaterialDef {
        name: hash = 0x947f841ebd24e096
        type: u8 = 0
        samplerValues: list2[embed] = {
            StaticMaterialShaderSamplerDef {
                TextureName: string = "DiffuseTexture"
                texturePath: file = 0xdd6da3996b0c24b0
                addressW: u32 = 1
                addressU: u32 = 1
                addressV: u32 = 1
                uncensoredTextures: map[hash,file] = {
                    0x811c9dc5 = 0xef46db3751d8e999
                    0x811c9dc5 = 0xef46db3751d8e999
                    0x811c9dc5 = 0xef46db3751d8e999
                }
                filterMin: u32 = 0
                filterMag: u32 = 0
            }
        }
        paramValues: list2[embed] = {
            StaticMaterialShaderParamDef {
                name: string = "TintColor"
                value: vec4 = { 0.5, 0.5, 0.5, 1 }
            }
        }
        shaderMacros: map[string,string] = {
            "DISABLE_SHADOWS" = "1"
            "NO_BAKED_LIGHTING" = "1"
            "NO_BAKED_LIGHTING" = "1"
        }
        techniques: list[embed] = {
            StaticMaterialTechniqueDef {
                name: string = "normal"
                passes: list[embed] = {
                    StaticMaterialPassDef {
                        shader: link = "Shaders/StaticMesh/DefaultEnv_Flat"
                        stencilEnable: bool = true
                        blendEnable: bool = true
                        stencilCompareFunc: u32 = 6
                        stencilMask: u32 = 255
                        srcColorBlendFactor: u32 = 6
                        dstColorBlendFactor: u32 = 7
                        cullEnable: bool = false
                        stencilReferenceVal: u8 = 7
                        stencilPassDepthPassOp: u32 = 5
                        writeMask: u32 = 63
                        depthEnable: bool = false
                        stencilFailOp: u32 = 2
                        stencilPassDepthFailOp: u32 = 2
                        PolygonDepthBiasEnable: bool = true
                        dstAlphaBlendFactor: u32 = 1
                        depthOffsetBias: f32 = -6
                        srcAlphaBlendFactor: u32 = 6
                        shaderMacros: map[string,string] = {
                            "NO_BAKED_LIGHTING" = "1"
                            "DISABLE_DEPTH_FOG" = "1"
                            "SKINNED_MATERIAL_ADDITIVE" = "1"
                        }
                        StencilReferenceId: hash = 0x3e5cc6c9
                        windingToCull: u32 = 0
                        paramValues: list[embed] = {
                            StaticMaterialShaderParamDef {
                                name: string = "TintColor"
                                value: vec4 = { 0.5, 0.5, 0.5, 1 }
                            }
                        }
                        depthCompareFunc: u32 = 0
                        depthOffsetSlope: f32 = 1
                    }
                }
            }
        }
        switches: list2[embed] = {
            StaticMaterialSwitchDef {
                name: string = "ALPHACLIP"
                on: bool = false
                group: string = "Billboard"
            }
        }
        childTechniques: list[embed] = {
            StaticMaterialChildTechniqueDef {
                name: string = "env_transition"
                parentName: string = "normal"
                shaderMacros: map[string,string] = {
                    "ENV_TRANSITION" = "1"
                    "ENV_TRANSITION" = "1"
                    "ENV_TRANSITION" = "1"
                }
            }
        }
        0xe251b20a: bool = false
        dynamicMaterial: pointer = DynamicMaterialDef {
            parameters: list[embed] = {
                DynamicMaterialParameterDef {
                    name: string = "Emissive_Color"
                    Enabled: bool = false
                    # driver: pointer variants seen: ColorGraphMaterialDriver, LerpMaterialDriver, GetMapPropFloatDynamicMaterialFloatDriver, SwitchMaterialDriver, BlendingSwitchMaterialDriver, FloatGraphMaterialDriver, PlayerPositionDynamicMaterialDriver, MinMaterialDriver, DistanceToPlayerMaterialFloatDriver, TimeMaterialDriver, NotMaterialDriver, TftPlayerPlacementDynamicMaterialFloatDriver
                    driver: pointer = ColorGraphMaterialDriver {
                        # driver: pointer variants seen: SineMaterialDriver, AnimationFractionDynamicMaterialFloatDriver
                        driver: pointer = SineMaterialDriver {
                            mDriver: pointer = TimeMaterialDriver {
                                LoopDuration: option[f32] = 24
                            }
                            mFrequency: f32 = 1.5
                            mScale: f32 = 0.35
                            mBias: f32 = 1.1
                        }
                        colors: embed = VfxAnimatedColorVariableData {
                            times: list[f32] = { 0, 0.2, 1 }
                            values: list[vec4] = { { 1, 1, 1, 0 }, { 1, 1, 1, 1 }, { 0, 0, 0, 0 } }
                            probabilityTables: list[pointer] = {
                                VfxProbabilityTableData {
                                    keyTimes: list[f32] = { 0, 1, 0.8 }
                                    keyValues: list[f32] = { 0.5, 1, 0.2 }
                                }
                            }
                        }
                    }
                }
            }
            staticSwitch: pointer = DynamicMaterialStaticSwitch {
                name: string = "ENABLE_SHAKE"
                driver: pointer = IsDeadDynamicMaterialBoolDriver {}
            }
            textures: list[embed] = {
                DynamicMaterialTextureSwapDef {
                    name: string = "Diffuse_Texture"
                    Enabled: bool = false
                    options: list[embed] = {
                        DynamicMaterialTextureSwapOption {
                            # driver: pointer variants seen: DelayedBoolMaterialDriver, HasBuffDynamicMaterialBoolDriver, IsAnimationPlayingDynamicMaterialBoolDriver
                            driver: pointer = DelayedBoolMaterialDriver {
                                # mBoolDriver: pointer variants seen: IsAnimationPlayingDynamicMaterialBoolDriver, HasBuffDynamicMaterialBoolDriver, GetMapPropBoolDynamicMaterialBoolDriver
                                mBoolDriver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                                    mAnimationNames: list[hash] = { 0xf318e52f, "Idle_Off1", 0xd7db7dde }
                                }
                                mDelayOn: f32 = 0.6
                                mDelayOff: f32 = 1.5
                            }
                            TextureName: file = 0x8757daa1fe20732b
                        }
                    }
                }
            }
        }
    }
    0x0ff54d2a = MapPlaceableContainer {
        items: map[hash,pointer] = {
            0x82ca268a = MapLightingVolume {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "LightingVolume2"
                mVisibilityFlags: u8 = 0
                sunColor: vec4 = { 0.7137, 0.6783, 0.6018, 1 }
                sunDirection: vec3 = { 0, 1, 0 }
                ScaleSunShadowIntensity: f32 = 0
                skyLightColor: vec4 = { 0.576, 0.5978, 0.6343, 1 }
                horizonColor: vec4 = { 0.4729, 0.5169, 0.5845, 1 }
                groundColor: vec4 = { 0.5171, 0.5583, 0.587, 1 }
                skyLightScale: f32 = 0.7
                lightMapColorScale: f32 = 2
                fogEnabled: bool = false
                SunRadiusForShadows: f32 = 250
                fogColor: vec4 = { 0.7059, 0.5373, 0.3333, 1 }
                fogAlternateColor: vec4 = { 0.651, 0.3176, 0.4784, 1 }
                fogStartAndEnd: vec2 = { 100, -1000 }
                SunIntensityScale: f32 = 0.6
                0xfccc2584: string = "ASSETS/Shared/Materials/EnvironmentMap/moonless_golf_8k.hdr"
                0xc6d048fc: f32 = 0
                0xe58451c3: f32 = 0
                fogEmissiveRemap: f32 = 1
                fogLowQualityModeEmissiveRemap: f32 = 0
            }
            0x7e298450 = MapParticle {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "Level7_Lux_Gradient_A1"
                mVisibilityFlags: u8 = 8
                system: link = "Maps/Shipping/Map22/Particles/Set14/Lux/Level7_Lux_Gradient_A"
                AllDimensions: bool = true
                startDisabled: bool = true
                AttachToCamera: bool = true
                quality: i32 = 28
                colorModulate: vec4 = { 1, 0.9686, 0.4902, 1 }
                visibilityMode: u32 = 1
                Transitional: bool = true
                eyeCandy: bool = true
                TextureOverride: pointer = 0x115b5460 {
                    TextureToOverride: file = 0xb964a098a508ebb2
                    TacticianIndex: u32 = 1
                }
            }
            0x8628098d = MapGroup {
                name: string = "group1"
                Transform: mtx44 = { /* mat4 */ }
            }
            0x6e8735cf = 0x00000000 {}
            0x2af1da1e = 0x00000000 {}
            0x8bcaaa65 = 0x00000000 {}
            0x8992e845 = MapAudio {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "MapAudio_Lux_Amb_Bedroom"
                mVisibilityFlags: u8 = 4
                EventName: string = "Play_sfx_tft_env_Lux_amb_loop_Bedroom"
                startTime: f32 = 10
            }
            0xfac7d1df = MapAnimatedProp {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "Generic_Interaction1"
                PropName: string = "TFT_Generic_Interaction"
                isClickable: bool = true
                0x670b6ae3: u8 = 6
                PlayIdleAnimation: bool = true
                IdleAnimationName: string = "Idle"
                SkinID: u32 = 1
                mVisibilityFlags: u8 = 55
                0x2cf1dfdd: bool = true
                quality: i32 = 28
            }
            0x760f18d4 = MapBehavior {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "MapBehavior_Clickable_Interaction1"
                Cue: string = "ArenaSkin_Clickable_Interaction1"
                Actions: list[pointer] = {
                    MapActionPlayAnimation {
                        PropName: string = "TFT_GoldMine_Home1"
                        AnimationName: string = "Click"
                        SkipIfModelInvisible: bool = true
                        0xa4404f0c: bool = true
                        startTime: f32 = 0.1
                        looping: bool = true
                        ForceRestart: bool = true
                    }
                    MapActionToggleMapParticle {
                        MapParticleName: list[string] = { "TFT_Clickable_Indicator1", "TFT_Clickable_Indicator2", "TFT_Clickable_Indicator3" }
                        shown: bool = false
                        startTime: f32 = 3
                    }
                    MapActionPlaySoundAtLocation {
                        SoundEventName: string = "Play_sfx_tft_env_Lux_click_e"
                        LocationName: string = "ClickLocator"
                        startTime: f32 = 0.7
                    }
                    MapActionCyclePropAnimation {
                        PropName: string = "TFT_Lux_Props_Wand"
                        AnimationList: list[embed] = {
                            MapActionAnimationData {
                                AnimationName: string = "Idle2"
                                ForceRestart: bool = true
                                looping: bool = true
                            }
                        }
                        startTime: f32 = 0.1
                        Shuffle: bool = true
                    }
                    MapActionSetVisibilityFlag {
                        VisibilityFlags: u8 = 28
                        startTime: f32 = 0.1
                        TransitionTime: f32 = 2.5
                        OperationType: u8 = 1
                    }
                    0x31306588 {
                        SwitchGroup: string = "TFT_BoardLevel"
                        SwitchState: string = "TFT_BoardLevel_1T2"
                        startTime: f32 = 2.6
                    }
                    MapActionFaceCamera {
                        Duration: f32 = 9999
                        PropNames: list2[string] = { "TFT_Set10Carousel_Props_Skin0", "TFT_SpiritBlossom_Props_Skin2_Win", "TFT_SpiritBlossom_Props_Skin2_Winstreak_FoxA" }
                    }
                    MapActionSetMaterialFloat {
                        startTime: f32 = 3.8
                        PropName: string = "TFT10_AnimProp_Akali_KDA"
                        Key: string = "visibility"
                        value: f32 = 1
                    }
                    MapActionCycleMapParticle {
                        MapParticleName: list[string] = { "TFT10_KDA_CarLights_Clickable1", "TFT10_KDA_CarLights_Clickable2", "TFT10_KDA_DJBoothVinyl_Clickable1" }
                        startTime: f32 = 1
                        Shuffle: bool = true
                    }
                    0x47046dd0 {
                        0x16d6bc74: hash = 0x1445efb3
                        startTime: f32 = 2
                    }
                    0xa0b62126 {
                        Duration: f32 = 2.5
                        TargetLightingVolume: hash = 0x3feff564
                        TargetColor: rgba = { 147, 115, 131, 255 }
                        flags: u8 = 15
                        0xc8e7634b: vec3 = { 0, 0.9, 0.15 }
                        0x61edf467: f32 = 0.8
                        0x31b6d8b3: f32 = 0.75
                        startTime: f32 = 2
                    }
                    0x1d9354fe {
                        startTime: f32 = 2
                        Duration: f32 = 3
                        flags: u8 = 7
                        TargetLightingVolume: hash = 0x7367c3b6
                        0xadf041ff: rgba = { 69, 41, 39, 255 }
                        0x81531cfa: rgba = { 51, 26, 26, 255 }
                        0x10b7535a: vec2 = { 0, -1200 }
                    }
                    MapActionPlayPostEffect {
                        startTime: f32 = 1
                        PostFxMaterial: link = "Characters/TFT_DawnbringerNightbringer_Props/Skins/Skin1/Materials/TFT_DawnbringerNightbringer_vfx1"
                        BlendInTime: f32 = 0.05
                        BlendOutTime: f32 = 0.2
                        Duration: f32 = 0.35
                    }
                    MapActionBuildUpMapParticle {
                        BuildupMapParticleNames: list[string] = { "TFT_Lair_ThroneRune1_1", "TFT_Lair_ThroneRune2_1", "TFT_Lair_ThroneRune3_1" }
                        BoomMapParticleName: string = "TFT5_Lair_ThroneBoom1"
                        BoomLifeTimeSec: f32 = 3
                        Shuffle: bool = true
                    }
                    0xc24051e7 {
                        constantValue: vec4 = { 0.125, 0, 0, 0 }
                        LerpTime: f32 = 0
                    }
                    0xaa3a17e9 {
                        startTime: f32 = 6.2
                    }
                }
                CooldownInSec: f32 = 1
                mVisibilityFlags: u8 = 119
            }
            0x64958246 = MapLocator {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "CameraIntroLocator1c1"
            }
            0xc723a0b3 = 0xb4fff93c {
                Transform: mtx44 = { /* mat4 */ }
                name: hash = 0xa464b13e
                MaxArmLength: f32 = 3700
                yaw: f32 = 180
                MinArmLength: f32 = 1200
                pitch: f32 = 41
                FieldOfView: f32 = 55
            }
            0x53c15a9e = GdsMapObject {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "LevelProp_TFT_BoardPoro"
                type: u8 = 10
                boxMin: vec3 = { 950.5598, 185.2235, 2651.823 }
                boxMax: vec3 = { 1021.0273, 234.5939, 2722.2908 }
                extraInfo: list[pointer] = {
                    GDSMapObjectAnimationInfo {
                        defaultAnimation: string = "idle1"
                    }
                }
            }
        }
    }
    0x39977ecc = MapPlaceableContainer {
        items: map[hash,pointer] = {
            0x82ca268a = MapLightingVolume {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "LightingVolume2"
                mVisibilityFlags: u8 = 0
                sunColor: vec4 = { 0.7137, 0.6783, 0.6018, 1 }
                sunDirection: vec3 = { 0, 1, 0 }
                ScaleSunShadowIntensity: f32 = 0
                skyLightColor: vec4 = { 0.576, 0.5978, 0.6343, 1 }
                horizonColor: vec4 = { 0.4729, 0.5169, 0.5845, 1 }
                groundColor: vec4 = { 0.5171, 0.5583, 0.587, 1 }
                skyLightScale: f32 = 0.7
                lightMapColorScale: f32 = 2
                fogEnabled: bool = false
                SunRadiusForShadows: f32 = 250
                fogColor: vec4 = { 0.7059, 0.5373, 0.3333, 1 }
                fogAlternateColor: vec4 = { 0.651, 0.3176, 0.4784, 1 }
                fogStartAndEnd: vec2 = { 100, -1000 }
                SunIntensityScale: f32 = 0.6
                0xfccc2584: string = "ASSETS/Shared/Materials/EnvironmentMap/moonless_golf_8k.hdr"
                0xc6d048fc: f32 = 0
                0xe58451c3: f32 = 0
                fogEmissiveRemap: f32 = 1
                fogLowQualityModeEmissiveRemap: f32 = 0
            }
            0x7e298450 = MapParticle {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "Level7_Lux_Gradient_A1"
                mVisibilityFlags: u8 = 8
                system: link = "Maps/Shipping/Map22/Particles/Set14/Lux/Level7_Lux_Gradient_A"
                AllDimensions: bool = true
                startDisabled: bool = true
                AttachToCamera: bool = true
                quality: i32 = 28
                colorModulate: vec4 = { 1, 0.9686, 0.4902, 1 }
                visibilityMode: u32 = 1
                Transitional: bool = true
                eyeCandy: bool = true
                TextureOverride: pointer = 0x115b5460 {
                    TextureToOverride: file = 0xb964a098a508ebb2
                    TacticianIndex: u32 = 1
                }
            }
            0x8628098d = MapGroup {
                name: string = "group1"
                Transform: mtx44 = { /* mat4 */ }
            }
            0x6e8735cf = 0x00000000 {}
            0x2af1da1e = 0x00000000 {}
            0x8bcaaa65 = 0x00000000 {}
            0x8992e845 = MapAudio {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "MapAudio_Lux_Amb_Bedroom"
                mVisibilityFlags: u8 = 4
                EventName: string = "Play_sfx_tft_env_Lux_amb_loop_Bedroom"
                startTime: f32 = 10
            }
            0xfac7d1df = MapAnimatedProp {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "Generic_Interaction1"
                PropName: string = "TFT_Generic_Interaction"
                isClickable: bool = true
                0x670b6ae3: u8 = 6
                PlayIdleAnimation: bool = true
                IdleAnimationName: string = "Idle"
                SkinID: u32 = 1
                mVisibilityFlags: u8 = 55
                0x2cf1dfdd: bool = true
                quality: i32 = 28
            }
            0x760f18d4 = MapBehavior {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "MapBehavior_Clickable_Interaction1"
                Cue: string = "ArenaSkin_Clickable_Interaction1"
                Actions: list[pointer] = {
                    MapActionPlayAnimation {
                        PropName: string = "TFT_GoldMine_Home1"
                        AnimationName: string = "Click"
                        SkipIfModelInvisible: bool = true
                        0xa4404f0c: bool = true
                        startTime: f32 = 0.1
                        looping: bool = true
                        ForceRestart: bool = true
                    }
                    MapActionToggleMapParticle {
                        MapParticleName: list[string] = { "TFT_Clickable_Indicator1", "TFT_Clickable_Indicator2", "TFT_Clickable_Indicator3" }
                        shown: bool = false
                        startTime: f32 = 3
                    }
                    MapActionPlaySoundAtLocation {
                        SoundEventName: string = "Play_sfx_tft_env_Lux_click_e"
                        LocationName: string = "ClickLocator"
                        startTime: f32 = 0.7
                    }
                    MapActionCyclePropAnimation {
                        PropName: string = "TFT_Lux_Props_Wand"
                        AnimationList: list[embed] = {
                            MapActionAnimationData {
                                AnimationName: string = "Idle2"
                                ForceRestart: bool = true
                                looping: bool = true
                            }
                        }
                        startTime: f32 = 0.1
                        Shuffle: bool = true
                    }
                    MapActionSetVisibilityFlag {
                        VisibilityFlags: u8 = 28
                        startTime: f32 = 0.1
                        TransitionTime: f32 = 2.5
                        OperationType: u8 = 1
                    }
                    0x31306588 {
                        SwitchGroup: string = "TFT_BoardLevel"
                        SwitchState: string = "TFT_BoardLevel_1T2"
                        startTime: f32 = 2.6
                    }
                    MapActionFaceCamera {
                        Duration: f32 = 9999
                        PropNames: list2[string] = { "TFT_Set10Carousel_Props_Skin0", "TFT_SpiritBlossom_Props_Skin2_Win", "TFT_SpiritBlossom_Props_Skin2_Winstreak_FoxA" }
                    }
                    MapActionSetMaterialFloat {
                        startTime: f32 = 3.8
                        PropName: string = "TFT10_AnimProp_Akali_KDA"
                        Key: string = "visibility"
                        value: f32 = 1
                    }
                    MapActionCycleMapParticle {
                        MapParticleName: list[string] = { "TFT10_KDA_CarLights_Clickable1", "TFT10_KDA_CarLights_Clickable2", "TFT10_KDA_DJBoothVinyl_Clickable1" }
                        startTime: f32 = 1
                        Shuffle: bool = true
                    }
                    0x47046dd0 {
                        0x16d6bc74: hash = 0x1445efb3
                        startTime: f32 = 2
                    }
                    0xa0b62126 {
                        Duration: f32 = 2.5
                        TargetLightingVolume: hash = 0x3feff564
                        TargetColor: rgba = { 147, 115, 131, 255 }
                        flags: u8 = 15
                        0xc8e7634b: vec3 = { 0, 0.9, 0.15 }
                        0x61edf467: f32 = 0.8
                        0x31b6d8b3: f32 = 0.75
                        startTime: f32 = 2
                    }
                    0x1d9354fe {
                        startTime: f32 = 2
                        Duration: f32 = 3
                        flags: u8 = 7
                        TargetLightingVolume: hash = 0x7367c3b6
                        0xadf041ff: rgba = { 69, 41, 39, 255 }
                        0x81531cfa: rgba = { 51, 26, 26, 255 }
                        0x10b7535a: vec2 = { 0, -1200 }
                    }
                    MapActionPlayPostEffect {
                        startTime: f32 = 1
                        PostFxMaterial: link = "Characters/TFT_DawnbringerNightbringer_Props/Skins/Skin1/Materials/TFT_DawnbringerNightbringer_vfx1"
                        BlendInTime: f32 = 0.05
                        BlendOutTime: f32 = 0.2
                        Duration: f32 = 0.35
                    }
                    MapActionBuildUpMapParticle {
                        BuildupMapParticleNames: list[string] = { "TFT_Lair_ThroneRune1_1", "TFT_Lair_ThroneRune2_1", "TFT_Lair_ThroneRune3_1" }
                        BoomMapParticleName: string = "TFT5_Lair_ThroneBoom1"
                        BoomLifeTimeSec: f32 = 3
                        Shuffle: bool = true
                    }
                    0xc24051e7 {
                        constantValue: vec4 = { 0.125, 0, 0, 0 }
                        LerpTime: f32 = 0
                    }
                    0xaa3a17e9 {
                        startTime: f32 = 6.2
                    }
                }
                CooldownInSec: f32 = 1
                mVisibilityFlags: u8 = 119
            }
            0x64958246 = MapLocator {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "CameraIntroLocator1c1"
            }
            0xc723a0b3 = 0xb4fff93c {
                Transform: mtx44 = { /* mat4 */ }
                name: hash = 0xa464b13e
                MaxArmLength: f32 = 3700
                yaw: f32 = 180
                MinArmLength: f32 = 1200
                pitch: f32 = 41
                FieldOfView: f32 = 55
            }
            0x53c15a9e = GdsMapObject {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "LevelProp_TFT_BoardPoro"
                type: u8 = 10
                boxMin: vec3 = { 950.5598, 185.2235, 2651.823 }
                boxMax: vec3 = { 1021.0273, 234.5939, 2722.2908 }
                extraInfo: list[pointer] = {
                    GDSMapObjectAnimationInfo {
                        defaultAnimation: string = "idle1"
                    }
                }
            }
        }
    }
    "Maps/MapGeometry/Map22/Chunks/Lux/Art_Lux" = MapPlaceableContainer {
        items: map[hash,pointer] = {
            0x82ca268a = MapLightingVolume {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "LightingVolume2"
                mVisibilityFlags: u8 = 0
                sunColor: vec4 = { 0.7137, 0.6783, 0.6018, 1 }
                sunDirection: vec3 = { 0, 1, 0 }
                ScaleSunShadowIntensity: f32 = 0
                skyLightColor: vec4 = { 0.576, 0.5978, 0.6343, 1 }
                horizonColor: vec4 = { 0.4729, 0.5169, 0.5845, 1 }
                groundColor: vec4 = { 0.5171, 0.5583, 0.587, 1 }
                skyLightScale: f32 = 0.7
                lightMapColorScale: f32 = 2
                fogEnabled: bool = false
                SunRadiusForShadows: f32 = 250
                fogColor: vec4 = { 0.7059, 0.5373, 0.3333, 1 }
                fogAlternateColor: vec4 = { 0.651, 0.3176, 0.4784, 1 }
                fogStartAndEnd: vec2 = { 100, -1000 }
                SunIntensityScale: f32 = 0.6
                0xfccc2584: string = "ASSETS/Shared/Materials/EnvironmentMap/moonless_golf_8k.hdr"
                0xc6d048fc: f32 = 0
                0xe58451c3: f32 = 0
                fogEmissiveRemap: f32 = 1
                fogLowQualityModeEmissiveRemap: f32 = 0
            }
            0x7e298450 = MapParticle {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "Level7_Lux_Gradient_A1"
                mVisibilityFlags: u8 = 8
                system: link = "Maps/Shipping/Map22/Particles/Set14/Lux/Level7_Lux_Gradient_A"
                AllDimensions: bool = true
                startDisabled: bool = true
                AttachToCamera: bool = true
                quality: i32 = 28
                colorModulate: vec4 = { 1, 0.9686, 0.4902, 1 }
                visibilityMode: u32 = 1
                Transitional: bool = true
                eyeCandy: bool = true
                TextureOverride: pointer = 0x115b5460 {
                    TextureToOverride: file = 0xb964a098a508ebb2
                    TacticianIndex: u32 = 1
                }
            }
            0x8628098d = MapGroup {
                name: string = "group1"
                Transform: mtx44 = { /* mat4 */ }
            }
            0x6e8735cf = 0x00000000 {}
            0x2af1da1e = 0x00000000 {}
            0x8bcaaa65 = 0x00000000 {}
            0x8992e845 = MapAudio {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "MapAudio_Lux_Amb_Bedroom"
                mVisibilityFlags: u8 = 4
                EventName: string = "Play_sfx_tft_env_Lux_amb_loop_Bedroom"
                startTime: f32 = 10
            }
            0xfac7d1df = MapAnimatedProp {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "Generic_Interaction1"
                PropName: string = "TFT_Generic_Interaction"
                isClickable: bool = true
                0x670b6ae3: u8 = 6
                PlayIdleAnimation: bool = true
                IdleAnimationName: string = "Idle"
                SkinID: u32 = 1
                mVisibilityFlags: u8 = 55
                0x2cf1dfdd: bool = true
                quality: i32 = 28
            }
            0x760f18d4 = MapBehavior {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "MapBehavior_Clickable_Interaction1"
                Cue: string = "ArenaSkin_Clickable_Interaction1"
                Actions: list[pointer] = {
                    MapActionPlayAnimation {
                        PropName: string = "TFT_GoldMine_Home1"
                        AnimationName: string = "Click"
                        SkipIfModelInvisible: bool = true
                        0xa4404f0c: bool = true
                        startTime: f32 = 0.1
                        looping: bool = true
                        ForceRestart: bool = true
                    }
                    MapActionToggleMapParticle {
                        MapParticleName: list[string] = { "TFT_Clickable_Indicator1", "TFT_Clickable_Indicator2", "TFT_Clickable_Indicator3" }
                        shown: bool = false
                        startTime: f32 = 3
                    }
                    MapActionPlaySoundAtLocation {
                        SoundEventName: string = "Play_sfx_tft_env_Lux_click_e"
                        LocationName: string = "ClickLocator"
                        startTime: f32 = 0.7
                    }
                    MapActionCyclePropAnimation {
                        PropName: string = "TFT_Lux_Props_Wand"
                        AnimationList: list[embed] = {
                            MapActionAnimationData {
                                AnimationName: string = "Idle2"
                                ForceRestart: bool = true
                                looping: bool = true
                            }
                        }
                        startTime: f32 = 0.1
                        Shuffle: bool = true
                    }
                    MapActionSetVisibilityFlag {
                        VisibilityFlags: u8 = 28
                        startTime: f32 = 0.1
                        TransitionTime: f32 = 2.5
                        OperationType: u8 = 1
                    }
                    0x31306588 {
                        SwitchGroup: string = "TFT_BoardLevel"
                        SwitchState: string = "TFT_BoardLevel_1T2"
                        startTime: f32 = 2.6
                    }
                    MapActionFaceCamera {
                        Duration: f32 = 9999
                        PropNames: list2[string] = { "TFT_Set10Carousel_Props_Skin0", "TFT_SpiritBlossom_Props_Skin2_Win", "TFT_SpiritBlossom_Props_Skin2_Winstreak_FoxA" }
                    }
                    MapActionSetMaterialFloat {
                        startTime: f32 = 3.8
                        PropName: string = "TFT10_AnimProp_Akali_KDA"
                        Key: string = "visibility"
                        value: f32 = 1
                    }
                    MapActionCycleMapParticle {
                        MapParticleName: list[string] = { "TFT10_KDA_CarLights_Clickable1", "TFT10_KDA_CarLights_Clickable2", "TFT10_KDA_DJBoothVinyl_Clickable1" }
                        startTime: f32 = 1
                        Shuffle: bool = true
                    }
                    0x47046dd0 {
                        0x16d6bc74: hash = 0x1445efb3
                        startTime: f32 = 2
                    }
                    0xa0b62126 {
                        Duration: f32 = 2.5
                        TargetLightingVolume: hash = 0x3feff564
                        TargetColor: rgba = { 147, 115, 131, 255 }
                        flags: u8 = 15
                        0xc8e7634b: vec3 = { 0, 0.9, 0.15 }
                        0x61edf467: f32 = 0.8
                        0x31b6d8b3: f32 = 0.75
                        startTime: f32 = 2
                    }
                    0x1d9354fe {
                        startTime: f32 = 2
                        Duration: f32 = 3
                        flags: u8 = 7
                        TargetLightingVolume: hash = 0x7367c3b6
                        0xadf041ff: rgba = { 69, 41, 39, 255 }
                        0x81531cfa: rgba = { 51, 26, 26, 255 }
                        0x10b7535a: vec2 = { 0, -1200 }
                    }
                    MapActionPlayPostEffect {
                        startTime: f32 = 1
                        PostFxMaterial: link = "Characters/TFT_DawnbringerNightbringer_Props/Skins/Skin1/Materials/TFT_DawnbringerNightbringer_vfx1"
                        BlendInTime: f32 = 0.05
                        BlendOutTime: f32 = 0.2
                        Duration: f32 = 0.35
                    }
                    MapActionBuildUpMapParticle {
                        BuildupMapParticleNames: list[string] = { "TFT_Lair_ThroneRune1_1", "TFT_Lair_ThroneRune2_1", "TFT_Lair_ThroneRune3_1" }
                        BoomMapParticleName: string = "TFT5_Lair_ThroneBoom1"
                        BoomLifeTimeSec: f32 = 3
                        Shuffle: bool = true
                    }
                    0xc24051e7 {
                        constantValue: vec4 = { 0.125, 0, 0, 0 }
                        LerpTime: f32 = 0
                    }
                    0xaa3a17e9 {
                        startTime: f32 = 6.2
                    }
                }
                CooldownInSec: f32 = 1
                mVisibilityFlags: u8 = 119
            }
            0x64958246 = MapLocator {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "CameraIntroLocator1c1"
            }
            0xc723a0b3 = 0xb4fff93c {
                Transform: mtx44 = { /* mat4 */ }
                name: hash = 0xa464b13e
                MaxArmLength: f32 = 3700
                yaw: f32 = 180
                MinArmLength: f32 = 1200
                pitch: f32 = 41
                FieldOfView: f32 = 55
            }
            0x53c15a9e = GdsMapObject {
                Transform: mtx44 = { /* mat4 */ }
                name: string = "LevelProp_TFT_BoardPoro"
                type: u8 = 10
                boxMin: vec3 = { 950.5598, 185.2235, 2651.823 }
                boxMax: vec3 = { 1021.0273, 234.5939, 2722.2908 }
                extraInfo: list[pointer] = {
                    GDSMapObjectAnimationInfo {
                        defaultAnimation: string = "idle1"
                    }
                }
            }
        }
    }
    "Maps/MapGeometry/Map22/Lux" = mapContainer {
        mapPath: string = "Maps/MapGeometry/Map22/Lux"
        components: list[pointer] = {
            MapSunProperties {
                sunColor: vec4 = { 0.549, 0.5059, 0.4314, 1 }
                sunDirection: vec3 = { -0.3848, 0.8271, -0.4096 }
                SunRadiusForShadows: f32 = 75
                skyLightColor: vec4 = { 0.7412, 0.6588, 0.4745, 1 }
                horizonColor: vec4 = { 0.5098, 0.3686, 0.298, 1 }
                groundColor: vec4 = { 0.3686, 0.2196, 0.3922, 1 }
                skyLightScale: f32 = 1.5
                fogEnabled: bool = false
                fogColor: vec4 = { 0.1, 0.06, 0.11, 1 }
                fogAlternateColor: vec4 = { 0.42, 0.38, 0.42, 1 }
                fogStartAndEnd: vec2 = { -1000, -20000 }
                fogEmissiveRemap: f32 = 1
                useBloom: bool = true
                ScaleSunShadowIntensity: f32 = 0.4
                lightMapColorScale: f32 = 2
                surfaceAreaToShadowMapScale: f32 = 0.015
                SunIntensityScale: f32 = 0.9
                0x52a5da10: bool = false
                fogLowQualityModeEmissiveRemap: f32 = 0
            }
            MapBakeProperties {
                LightgridOverallScale: f32 = 0.85
                lightGridCharacterFullBrightIntensity: f32 = 0.5
                LightgridScaleBounceContribution: f32 = 2
                lightGridFileName: string = "ASSETS/Maps/Lightmaps/Maps/MapGeometry/Map22/Lux/LightGrid.dat"
                0xa1244870: map[hash,embed] = {
                    0x516caf48 = MapPerInstanceInfo {
                        shadowMapPath: string = "ASSETS/Maps/Lightmaps/Maps/MapGeometry/Map22/Carousel_Set10/StationaryShadows_0.tex"
                        shadowMapUVScaleAndBias: vec4 = { 0.374, 0.187, 0.002, 0.001 }
                    }
                }
                RmaStaticLightGridTexturePath: file = 0xe467f08075f27046
                RmaStaticLightGridIntensityScale: f32 = 0
                StationaryLightChannelAssignments: map[hash,u8] = {
                    0xb8f1e138 = 0
                    0xe2e95577 = 0
                }
            }
            MapLightingV2 {
                MinimumEnvironmentColorContribution: f32 = 0.9
            }
            MapNavGrid {
                NavGridPath: string = "ASSETS/Maps/NavGrid/Map22/Arena_Set14_Lux_Navgrid.aimesh_ngrid"
                NavGridConfig: link = 0x34b2d03a
            }
            TftMapCutsceneComponent {
                CutsceneEntries: map[hash,link] = {
                    "ArenaIntro" = 0x70a34484
                    "ArenaIntro" = 0x06ddeab7
                    "ArenaIntro" = 0xbb76c424
                }
            }
            MapThemeMusic {
                LocalThemeMusic: string = "Play_mus_map22_Set14_Lux"
                EnterBoardEvent: string = "Set_State_mus_map22_Set14_Lux_enter"
                ExitBoardEvent: string = "Set_State_mus_map22_Set14_Lux_exit"
                0x0da9cf64: map[string,string] = {
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                }
                ThemeMusicTransitionEvent: string = "Play_sfx_tft_action_camera_board_change"
            }
            0x00000000 {}
            MapContainsOtherMaps {
                MapContainerLocations: link = "Maps/MapGeometry/Map22/Chunks/Default/Spawn_Locations"
            }
            TftMapTransitionPositions {
                PositionLocators: list2[hash] = { 0x56fc659d, 0x4efc5905, 0x4bfc544c }
            }
            MapContextualClick {
                ClickParticles: map[string,link] = {
                    "Ground" = "Maps/Particles/TFT/MapClicks/Set17/StreetFashion/MapClick_Ground01"
                    "Liquid" = "Maps/Particles/TFT/MapClicks/Common/MapClick_Splash"
                    "Ground" = "Maps/Particles/TFT/MapClicks/Common/MapClick_Ground"
                }
            }
            MapClouds {
                CloudsTexturePath: file = 0x3379e2b7ab1245eb
                CloudShadowSunLightColor: vec4 = { 0.3725, 0.3725, 0.3725, 1 }
                Layers: list[embed] = {
                    MapCloudsLayer {
                        Scale: f32 = 8
                        Speed: f32 = -0.06
                        direction: vec2 = { 1, 0.2 }
                    }
                }
                IsEyeCandy: bool = true
            }
        }
        boundsMax: vec2 = { 4000, 4000 }
        lowestWalkableHeight: f32 = -100
        MeshCombineRadius: f32 = 5000
        chunks: map[hash,link] = {
            "Audio_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Audio_Lux"
            "Design_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Design_Lux"
            "Lighting_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Lighting_Lux"
        }
        boundsMin: vec2 = { -500, 0 }
    }
    "Maps/MapGeometry/Map22/Galaxy_LandingSite" = mapContainer {
        mapPath: string = "Maps/MapGeometry/Map22/Lux"
        components: list[pointer] = {
            MapSunProperties {
                sunColor: vec4 = { 0.549, 0.5059, 0.4314, 1 }
                sunDirection: vec3 = { -0.3848, 0.8271, -0.4096 }
                SunRadiusForShadows: f32 = 75
                skyLightColor: vec4 = { 0.7412, 0.6588, 0.4745, 1 }
                horizonColor: vec4 = { 0.5098, 0.3686, 0.298, 1 }
                groundColor: vec4 = { 0.3686, 0.2196, 0.3922, 1 }
                skyLightScale: f32 = 1.5
                fogEnabled: bool = false
                fogColor: vec4 = { 0.1, 0.06, 0.11, 1 }
                fogAlternateColor: vec4 = { 0.42, 0.38, 0.42, 1 }
                fogStartAndEnd: vec2 = { -1000, -20000 }
                fogEmissiveRemap: f32 = 1
                useBloom: bool = true
                ScaleSunShadowIntensity: f32 = 0.4
                lightMapColorScale: f32 = 2
                surfaceAreaToShadowMapScale: f32 = 0.015
                SunIntensityScale: f32 = 0.9
                0x52a5da10: bool = false
                fogLowQualityModeEmissiveRemap: f32 = 0
            }
            MapBakeProperties {
                LightgridOverallScale: f32 = 0.85
                lightGridCharacterFullBrightIntensity: f32 = 0.5
                LightgridScaleBounceContribution: f32 = 2
                lightGridFileName: string = "ASSETS/Maps/Lightmaps/Maps/MapGeometry/Map22/Lux/LightGrid.dat"
                0xa1244870: map[hash,embed] = {
                    0x516caf48 = MapPerInstanceInfo {
                        shadowMapPath: string = "ASSETS/Maps/Lightmaps/Maps/MapGeometry/Map22/Carousel_Set10/StationaryShadows_0.tex"
                        shadowMapUVScaleAndBias: vec4 = { 0.374, 0.187, 0.002, 0.001 }
                    }
                }
                RmaStaticLightGridTexturePath: file = 0xe467f08075f27046
                RmaStaticLightGridIntensityScale: f32 = 0
                StationaryLightChannelAssignments: map[hash,u8] = {
                    0xb8f1e138 = 0
                    0xe2e95577 = 0
                }
            }
            MapLightingV2 {
                MinimumEnvironmentColorContribution: f32 = 0.9
            }
            MapNavGrid {
                NavGridPath: string = "ASSETS/Maps/NavGrid/Map22/Arena_Set14_Lux_Navgrid.aimesh_ngrid"
                NavGridConfig: link = 0x34b2d03a
            }
            TftMapCutsceneComponent {
                CutsceneEntries: map[hash,link] = {
                    "ArenaIntro" = 0x70a34484
                    "ArenaIntro" = 0x06ddeab7
                    "ArenaIntro" = 0xbb76c424
                }
            }
            MapThemeMusic {
                LocalThemeMusic: string = "Play_mus_map22_Set14_Lux"
                EnterBoardEvent: string = "Set_State_mus_map22_Set14_Lux_enter"
                ExitBoardEvent: string = "Set_State_mus_map22_Set14_Lux_exit"
                0x0da9cf64: map[string,string] = {
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                }
                ThemeMusicTransitionEvent: string = "Play_sfx_tft_action_camera_board_change"
            }
            0x00000000 {}
            MapContainsOtherMaps {
                MapContainerLocations: link = "Maps/MapGeometry/Map22/Chunks/Default/Spawn_Locations"
            }
            TftMapTransitionPositions {
                PositionLocators: list2[hash] = { 0x56fc659d, 0x4efc5905, 0x4bfc544c }
            }
            MapContextualClick {
                ClickParticles: map[string,link] = {
                    "Ground" = "Maps/Particles/TFT/MapClicks/Set17/StreetFashion/MapClick_Ground01"
                    "Liquid" = "Maps/Particles/TFT/MapClicks/Common/MapClick_Splash"
                    "Ground" = "Maps/Particles/TFT/MapClicks/Common/MapClick_Ground"
                }
            }
            MapClouds {
                CloudsTexturePath: file = 0x3379e2b7ab1245eb
                CloudShadowSunLightColor: vec4 = { 0.3725, 0.3725, 0.3725, 1 }
                Layers: list[embed] = {
                    MapCloudsLayer {
                        Scale: f32 = 8
                        Speed: f32 = -0.06
                        direction: vec2 = { 1, 0.2 }
                    }
                }
                IsEyeCandy: bool = true
            }
        }
        boundsMax: vec2 = { 4000, 4000 }
        lowestWalkableHeight: f32 = -100
        MeshCombineRadius: f32 = 5000
        chunks: map[hash,link] = {
            "Audio_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Audio_Lux"
            "Design_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Design_Lux"
            "Lighting_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Lighting_Lux"
        }
        boundsMin: vec2 = { -500, 0 }
    }
    "Maps/MapGeometry/Map22/LandmarksOfRuneterra_Day" = mapContainer {
        mapPath: string = "Maps/MapGeometry/Map22/Lux"
        components: list[pointer] = {
            MapSunProperties {
                sunColor: vec4 = { 0.549, 0.5059, 0.4314, 1 }
                sunDirection: vec3 = { -0.3848, 0.8271, -0.4096 }
                SunRadiusForShadows: f32 = 75
                skyLightColor: vec4 = { 0.7412, 0.6588, 0.4745, 1 }
                horizonColor: vec4 = { 0.5098, 0.3686, 0.298, 1 }
                groundColor: vec4 = { 0.3686, 0.2196, 0.3922, 1 }
                skyLightScale: f32 = 1.5
                fogEnabled: bool = false
                fogColor: vec4 = { 0.1, 0.06, 0.11, 1 }
                fogAlternateColor: vec4 = { 0.42, 0.38, 0.42, 1 }
                fogStartAndEnd: vec2 = { -1000, -20000 }
                fogEmissiveRemap: f32 = 1
                useBloom: bool = true
                ScaleSunShadowIntensity: f32 = 0.4
                lightMapColorScale: f32 = 2
                surfaceAreaToShadowMapScale: f32 = 0.015
                SunIntensityScale: f32 = 0.9
                0x52a5da10: bool = false
                fogLowQualityModeEmissiveRemap: f32 = 0
            }
            MapBakeProperties {
                LightgridOverallScale: f32 = 0.85
                lightGridCharacterFullBrightIntensity: f32 = 0.5
                LightgridScaleBounceContribution: f32 = 2
                lightGridFileName: string = "ASSETS/Maps/Lightmaps/Maps/MapGeometry/Map22/Lux/LightGrid.dat"
                0xa1244870: map[hash,embed] = {
                    0x516caf48 = MapPerInstanceInfo {
                        shadowMapPath: string = "ASSETS/Maps/Lightmaps/Maps/MapGeometry/Map22/Carousel_Set10/StationaryShadows_0.tex"
                        shadowMapUVScaleAndBias: vec4 = { 0.374, 0.187, 0.002, 0.001 }
                    }
                }
                RmaStaticLightGridTexturePath: file = 0xe467f08075f27046
                RmaStaticLightGridIntensityScale: f32 = 0
                StationaryLightChannelAssignments: map[hash,u8] = {
                    0xb8f1e138 = 0
                    0xe2e95577 = 0
                }
            }
            MapLightingV2 {
                MinimumEnvironmentColorContribution: f32 = 0.9
            }
            MapNavGrid {
                NavGridPath: string = "ASSETS/Maps/NavGrid/Map22/Arena_Set14_Lux_Navgrid.aimesh_ngrid"
                NavGridConfig: link = 0x34b2d03a
            }
            TftMapCutsceneComponent {
                CutsceneEntries: map[hash,link] = {
                    "ArenaIntro" = 0x70a34484
                    "ArenaIntro" = 0x06ddeab7
                    "ArenaIntro" = 0xbb76c424
                }
            }
            MapThemeMusic {
                LocalThemeMusic: string = "Play_mus_map22_Set14_Lux"
                EnterBoardEvent: string = "Set_State_mus_map22_Set14_Lux_enter"
                ExitBoardEvent: string = "Set_State_mus_map22_Set14_Lux_exit"
                0x0da9cf64: map[string,string] = {
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                    "TFT_BoardLevel" = "TFT_BoardLevel_1"
                }
                ThemeMusicTransitionEvent: string = "Play_sfx_tft_action_camera_board_change"
            }
            0x00000000 {}
            MapContainsOtherMaps {
                MapContainerLocations: link = "Maps/MapGeometry/Map22/Chunks/Default/Spawn_Locations"
            }
            TftMapTransitionPositions {
                PositionLocators: list2[hash] = { 0x56fc659d, 0x4efc5905, 0x4bfc544c }
            }
            MapContextualClick {
                ClickParticles: map[string,link] = {
                    "Ground" = "Maps/Particles/TFT/MapClicks/Set17/StreetFashion/MapClick_Ground01"
                    "Liquid" = "Maps/Particles/TFT/MapClicks/Common/MapClick_Splash"
                    "Ground" = "Maps/Particles/TFT/MapClicks/Common/MapClick_Ground"
                }
            }
            MapClouds {
                CloudsTexturePath: file = 0x3379e2b7ab1245eb
                CloudShadowSunLightColor: vec4 = { 0.3725, 0.3725, 0.3725, 1 }
                Layers: list[embed] = {
                    MapCloudsLayer {
                        Scale: f32 = 8
                        Speed: f32 = -0.06
                        direction: vec2 = { 1, 0.2 }
                    }
                }
                IsEyeCandy: bool = true
            }
        }
        boundsMax: vec2 = { 4000, 4000 }
        lowestWalkableHeight: f32 = -100
        MeshCombineRadius: f32 = 5000
        chunks: map[hash,link] = {
            "Audio_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Audio_Lux"
            "Design_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Design_Lux"
            "Lighting_Lux" = "Maps/MapGeometry/Map22/Chunks/Lux/Lighting_Lux"
        }
        boundsMin: vec2 = { -500, 0 }
    }
    0x70a34484 = TftCutscene {
        Duration: f32 = 10
        Entries: list2[pointer] = {
            TftCutsceneProxyClip {
                priority: u32 = 10
                Duration: f32 = 5
                BlackboardGameObjectOriginal: string = "IntroProp"
                BlackboardGameObjectProxy: string = "IntroPropProxy"
                TriggerTime: f32 = 2.33
                0x58226563: bool = false
            }
            TftCutsceneAnimClip {
                priority: u32 = 9
                Duration: f32 = 5
                BlackboardGameObjectName: string = "IntroPropProxy"
                Animation: string = "Intro"
                PauseOnEnd: bool = true
                ReportBone: list2[embed] = {
                    TftCutsceneReportBone {
                        boneName: string = "GameCamera"
                        BlackboardName: string = "CameraData"
                    }
                }
                TriggerTime: f32 = 999999
                Loop: bool = true
                SpeedRatio: f32 = 0.085
                StartSkipToTime: f32 = 1
                PostStartModifiers: list2[pointer] = {
                    TftAnimClipOverrideModifier {
                        Animation: string = "Idle01"
                    }
                }
                BLEND: bool = true
                StartPaused: bool = true
            }
            TftCutsceneTftCamClip {
                priority: u32 = 8
                Duration: f32 = 5
                BlackboardCameraBone: string = "CameraData"
                OverrideFov: bool = true
                BlackboardFovBone: string = "FovData"
                AssociatedPlayers: list2[string] = { "Player" }
                FarClipPlane: f32 = 3500
                NearClipPlane: f32 = 1
                TriggerTime: f32 = 0.5
                0x6595891e: bool = false
            }
            TftCutsceneUiToggleClip {
                Duration: f32 = 10
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                UiClearTooltips: u32 = 2
                UiHideShop: u32 = 2
                UiHideTraitTracker: u32 = 2
                0xc8bac36a: u32 = 2
                UiHideScoreboard: u32 = 2
                UiHideStage: u32 = 2
                UiHideMinimap: u32 = 2
                UiHideFloatingText: u32 = 2
                UiMobileHideShopButton: u32 = 2
                UiMobileHideHeaderButtons: u32 = 2
                UiMobileShouldClearOpenMenus: u32 = 2
                UiHideHealthBars: u32 = 2
            }
            TftCutsceneInputClip {
                Duration: f32 = 5
                BlackboardPlayers: list2[string] = { "Player" }
                DisableTftInput: bool = false
            }
            TftCutsceneCinematicBarsClip {
                Duration: f32 = 5
                EnablePillarBox: bool = true
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                EnableLetterBox: bool = true
                LetterBoxRatio: f32 = 1.778
                PillarBoxRatio: f32 = 1.778
            }
            TftCutsceneSetPositionAction {
                GameObjectBlackboardName: string = "IntroPropProxy"
                PositionBlackboardName: string = "ArenaPos"
                priority: u32 = 9
                TriggerTime: f32 = 999999
            }
            TftCutsceneMapPropAnimClip {
                TriggerTime: f32 = 5
                Duration: f32 = 2.266
                BlackboardGameObjectName: string = "TFT_Lux_Props_Wand"
                AnimationName: string = "Intro"
                priority: u32 = 9
            }
            TftCutsceneCamSfxClip {
                TriggerTime: f32 = 0.4
                Duration: f32 = 11
                StartAudioEvent: string = "Play_sfx_tft_env_Lux_intro"
                StopAudioEvent: string = "Stop_sfx_tft_env_Lux_intro"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
            }
            TftCutsceneCamLerpClip {
                TriggerTime: f32 = 6
                priority: u32 = 1
                BlackboardCameraBone: string = "CameraBone1"
                OverrideFov: bool = true
                BlackboardFovBone: string = "FovBone1"
                AssociatedPlayer: string = "Player"
                FarClipPlane: f32 = 22500
                Duration: f32 = 2.1
                EasingType: u8 = 8
            }
            TftCutsceneCamVfxClip {
                TriggerTime: f32 = 5.1
                Duration: f32 = 20
                BlackboardVfxSource: string = "IntroProp"
                effectKey: string = "TFT_T1ESports_Props_Skin02_Intro_VFX_End"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                VisibleFilter: u32 = 1
                0x4935e06f: bool = true
                priority: u32 = 8
            }
            TftCutscenePostFxClip {
                TriggerTime: f32 = 4.1
                Duration: f32 = 1.5
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                BlendInTime: f32 = 0.8
                BlendOutTime: f32 = 0.15
                effectKey: string = "T1ESports_Intro_RadialBlur"
                BlackboardEffectSource: string = "IntroProp"
                VisibleFilter: u32 = 1
            }
            TftCutscenePosVfxClip {
                TriggerTime: f32 = 5
                Duration: f32 = 2
                BlackboardVfxSource: string = "IntroProp"
                effectKey: string = "TFT_T1ESports_Props_Skin02_Intro_VFX_Logolight"
                0x6230e799: string = "ArenaPos"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                0x82ea4a57: bool = true
                priority: u32 = 1
                HideWhenNotViewed: bool = true
            }
            0xd0da4932 {
                Duration: f32 = 2.3
                BlackboardOffsetPosition: string = "MapPos"
                AssociatedPlayers: list2[string] = { "Player" }
                Overrides: list2[embed] = {
                    TftCutsceneCamOverrideEntry {
                        ValueStart: f32 = 3193.3401
                        ValueEnd: f32 = 3109.5
                        OverrideType: u32 = 1
                        ValueEndType: u32 = 1
                    }
                }
                TriggerTime: f32 = 2.3
                VisibleFilter: u32 = 1
            }
            TftCutsceneObjVfxClip {
                TriggerTime: f32 = 999999
                Duration: f32 = 6
                BlackboardVfxSource: string = "IntroPropProxy"
                effectKey: string = "TFT_SpiritBlossom_Env_Intro_Env"
                BlackboardTargetObject: string = "IntroPropProxy"
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                TargetBone: string = "Root"
                HideWhenNotViewed: bool = true
                0x30c747df: bool = true
            }
            TftCutsceneColorFxClip {
                TriggerTime: f32 = 3.9
                Duration: f32 = 0.6
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                VisibleFilter: u32 = 2
                BlendInTime: f32 = 0.3
                BlendOutTime: f32 = 0.3
                Color: rgba = { 10, 10, 10, 255 }
                priority: u32 = 10
            }
        }
        # initializer: pointer variants seen: TftCutsceneArenaIntroInitializer, TftCutsceneArenaIntroAllPlayersInitializer
        initializer: pointer = TftCutsceneArenaIntroInitializer {
            LocatorBlackboardName: string = "IntroPos"
            CutscenePositionLocatorName: string = "FinisherLocator"
            ArenaLocatorBlackboardName: string = "ArenaPos"
            ArenaPositionLocatorName: string = "IslandLocator"
            ArenaOwnerBlackboardName: string = "Player"
            PropNames: list2[embed] = {
                TftCutsceneAddMapProp {
                    MapPropName: string = "IntroProp"
                    BlackboardName: string = "IntroProp"
                }
            }
            IsLocatorArenaSpecific: bool = true
        }
    }
    0x06ddeab7 = TftCutscene {
        Duration: f32 = 10
        Entries: list2[pointer] = {
            TftCutsceneProxyClip {
                priority: u32 = 10
                Duration: f32 = 5
                BlackboardGameObjectOriginal: string = "IntroProp"
                BlackboardGameObjectProxy: string = "IntroPropProxy"
                TriggerTime: f32 = 2.33
                0x58226563: bool = false
            }
            TftCutsceneAnimClip {
                priority: u32 = 9
                Duration: f32 = 5
                BlackboardGameObjectName: string = "IntroPropProxy"
                Animation: string = "Intro"
                PauseOnEnd: bool = true
                ReportBone: list2[embed] = {
                    TftCutsceneReportBone {
                        boneName: string = "GameCamera"
                        BlackboardName: string = "CameraData"
                    }
                }
                TriggerTime: f32 = 999999
                Loop: bool = true
                SpeedRatio: f32 = 0.085
                StartSkipToTime: f32 = 1
                PostStartModifiers: list2[pointer] = {
                    TftAnimClipOverrideModifier {
                        Animation: string = "Idle01"
                    }
                }
                BLEND: bool = true
                StartPaused: bool = true
            }
            TftCutsceneTftCamClip {
                priority: u32 = 8
                Duration: f32 = 5
                BlackboardCameraBone: string = "CameraData"
                OverrideFov: bool = true
                BlackboardFovBone: string = "FovData"
                AssociatedPlayers: list2[string] = { "Player" }
                FarClipPlane: f32 = 3500
                NearClipPlane: f32 = 1
                TriggerTime: f32 = 0.5
                0x6595891e: bool = false
            }
            TftCutsceneUiToggleClip {
                Duration: f32 = 10
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                UiClearTooltips: u32 = 2
                UiHideShop: u32 = 2
                UiHideTraitTracker: u32 = 2
                0xc8bac36a: u32 = 2
                UiHideScoreboard: u32 = 2
                UiHideStage: u32 = 2
                UiHideMinimap: u32 = 2
                UiHideFloatingText: u32 = 2
                UiMobileHideShopButton: u32 = 2
                UiMobileHideHeaderButtons: u32 = 2
                UiMobileShouldClearOpenMenus: u32 = 2
                UiHideHealthBars: u32 = 2
            }
            TftCutsceneInputClip {
                Duration: f32 = 5
                BlackboardPlayers: list2[string] = { "Player" }
                DisableTftInput: bool = false
            }
            TftCutsceneCinematicBarsClip {
                Duration: f32 = 5
                EnablePillarBox: bool = true
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                EnableLetterBox: bool = true
                LetterBoxRatio: f32 = 1.778
                PillarBoxRatio: f32 = 1.778
            }
            TftCutsceneSetPositionAction {
                GameObjectBlackboardName: string = "IntroPropProxy"
                PositionBlackboardName: string = "ArenaPos"
                priority: u32 = 9
                TriggerTime: f32 = 999999
            }
            TftCutsceneMapPropAnimClip {
                TriggerTime: f32 = 5
                Duration: f32 = 2.266
                BlackboardGameObjectName: string = "TFT_Lux_Props_Wand"
                AnimationName: string = "Intro"
                priority: u32 = 9
            }
            TftCutsceneCamSfxClip {
                TriggerTime: f32 = 0.4
                Duration: f32 = 11
                StartAudioEvent: string = "Play_sfx_tft_env_Lux_intro"
                StopAudioEvent: string = "Stop_sfx_tft_env_Lux_intro"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
            }
            TftCutsceneCamLerpClip {
                TriggerTime: f32 = 6
                priority: u32 = 1
                BlackboardCameraBone: string = "CameraBone1"
                OverrideFov: bool = true
                BlackboardFovBone: string = "FovBone1"
                AssociatedPlayer: string = "Player"
                FarClipPlane: f32 = 22500
                Duration: f32 = 2.1
                EasingType: u8 = 8
            }
            TftCutsceneCamVfxClip {
                TriggerTime: f32 = 5.1
                Duration: f32 = 20
                BlackboardVfxSource: string = "IntroProp"
                effectKey: string = "TFT_T1ESports_Props_Skin02_Intro_VFX_End"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                VisibleFilter: u32 = 1
                0x4935e06f: bool = true
                priority: u32 = 8
            }
            TftCutscenePostFxClip {
                TriggerTime: f32 = 4.1
                Duration: f32 = 1.5
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                BlendInTime: f32 = 0.8
                BlendOutTime: f32 = 0.15
                effectKey: string = "T1ESports_Intro_RadialBlur"
                BlackboardEffectSource: string = "IntroProp"
                VisibleFilter: u32 = 1
            }
            TftCutscenePosVfxClip {
                TriggerTime: f32 = 5
                Duration: f32 = 2
                BlackboardVfxSource: string = "IntroProp"
                effectKey: string = "TFT_T1ESports_Props_Skin02_Intro_VFX_Logolight"
                0x6230e799: string = "ArenaPos"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                0x82ea4a57: bool = true
                priority: u32 = 1
                HideWhenNotViewed: bool = true
            }
            0xd0da4932 {
                Duration: f32 = 2.3
                BlackboardOffsetPosition: string = "MapPos"
                AssociatedPlayers: list2[string] = { "Player" }
                Overrides: list2[embed] = {
                    TftCutsceneCamOverrideEntry {
                        ValueStart: f32 = 3193.3401
                        ValueEnd: f32 = 3109.5
                        OverrideType: u32 = 1
                        ValueEndType: u32 = 1
                    }
                }
                TriggerTime: f32 = 2.3
                VisibleFilter: u32 = 1
            }
            TftCutsceneObjVfxClip {
                TriggerTime: f32 = 999999
                Duration: f32 = 6
                BlackboardVfxSource: string = "IntroPropProxy"
                effectKey: string = "TFT_SpiritBlossom_Env_Intro_Env"
                BlackboardTargetObject: string = "IntroPropProxy"
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                TargetBone: string = "Root"
                HideWhenNotViewed: bool = true
                0x30c747df: bool = true
            }
            TftCutsceneColorFxClip {
                TriggerTime: f32 = 3.9
                Duration: f32 = 0.6
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                VisibleFilter: u32 = 2
                BlendInTime: f32 = 0.3
                BlendOutTime: f32 = 0.3
                Color: rgba = { 10, 10, 10, 255 }
                priority: u32 = 10
            }
        }
        # initializer: pointer variants seen: TftCutsceneArenaIntroInitializer, TftCutsceneArenaIntroAllPlayersInitializer
        initializer: pointer = TftCutsceneArenaIntroInitializer {
            LocatorBlackboardName: string = "IntroPos"
            CutscenePositionLocatorName: string = "FinisherLocator"
            ArenaLocatorBlackboardName: string = "ArenaPos"
            ArenaPositionLocatorName: string = "IslandLocator"
            ArenaOwnerBlackboardName: string = "Player"
            PropNames: list2[embed] = {
                TftCutsceneAddMapProp {
                    MapPropName: string = "IntroProp"
                    BlackboardName: string = "IntroProp"
                }
            }
            IsLocatorArenaSpecific: bool = true
        }
    }
    0xbb76c424 = TftCutscene {
        Duration: f32 = 10
        Entries: list2[pointer] = {
            TftCutsceneProxyClip {
                priority: u32 = 10
                Duration: f32 = 5
                BlackboardGameObjectOriginal: string = "IntroProp"
                BlackboardGameObjectProxy: string = "IntroPropProxy"
                TriggerTime: f32 = 2.33
                0x58226563: bool = false
            }
            TftCutsceneAnimClip {
                priority: u32 = 9
                Duration: f32 = 5
                BlackboardGameObjectName: string = "IntroPropProxy"
                Animation: string = "Intro"
                PauseOnEnd: bool = true
                ReportBone: list2[embed] = {
                    TftCutsceneReportBone {
                        boneName: string = "GameCamera"
                        BlackboardName: string = "CameraData"
                    }
                }
                TriggerTime: f32 = 999999
                Loop: bool = true
                SpeedRatio: f32 = 0.085
                StartSkipToTime: f32 = 1
                PostStartModifiers: list2[pointer] = {
                    TftAnimClipOverrideModifier {
                        Animation: string = "Idle01"
                    }
                }
                BLEND: bool = true
                StartPaused: bool = true
            }
            TftCutsceneTftCamClip {
                priority: u32 = 8
                Duration: f32 = 5
                BlackboardCameraBone: string = "CameraData"
                OverrideFov: bool = true
                BlackboardFovBone: string = "FovData"
                AssociatedPlayers: list2[string] = { "Player" }
                FarClipPlane: f32 = 3500
                NearClipPlane: f32 = 1
                TriggerTime: f32 = 0.5
                0x6595891e: bool = false
            }
            TftCutsceneUiToggleClip {
                Duration: f32 = 10
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                UiClearTooltips: u32 = 2
                UiHideShop: u32 = 2
                UiHideTraitTracker: u32 = 2
                0xc8bac36a: u32 = 2
                UiHideScoreboard: u32 = 2
                UiHideStage: u32 = 2
                UiHideMinimap: u32 = 2
                UiHideFloatingText: u32 = 2
                UiMobileHideShopButton: u32 = 2
                UiMobileHideHeaderButtons: u32 = 2
                UiMobileShouldClearOpenMenus: u32 = 2
                UiHideHealthBars: u32 = 2
            }
            TftCutsceneInputClip {
                Duration: f32 = 5
                BlackboardPlayers: list2[string] = { "Player" }
                DisableTftInput: bool = false
            }
            TftCutsceneCinematicBarsClip {
                Duration: f32 = 5
                EnablePillarBox: bool = true
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                EnableLetterBox: bool = true
                LetterBoxRatio: f32 = 1.778
                PillarBoxRatio: f32 = 1.778
            }
            TftCutsceneSetPositionAction {
                GameObjectBlackboardName: string = "IntroPropProxy"
                PositionBlackboardName: string = "ArenaPos"
                priority: u32 = 9
                TriggerTime: f32 = 999999
            }
            TftCutsceneMapPropAnimClip {
                TriggerTime: f32 = 5
                Duration: f32 = 2.266
                BlackboardGameObjectName: string = "TFT_Lux_Props_Wand"
                AnimationName: string = "Intro"
                priority: u32 = 9
            }
            TftCutsceneCamSfxClip {
                TriggerTime: f32 = 0.4
                Duration: f32 = 11
                StartAudioEvent: string = "Play_sfx_tft_env_Lux_intro"
                StopAudioEvent: string = "Stop_sfx_tft_env_Lux_intro"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
            }
            TftCutsceneCamLerpClip {
                TriggerTime: f32 = 6
                priority: u32 = 1
                BlackboardCameraBone: string = "CameraBone1"
                OverrideFov: bool = true
                BlackboardFovBone: string = "FovBone1"
                AssociatedPlayer: string = "Player"
                FarClipPlane: f32 = 22500
                Duration: f32 = 2.1
                EasingType: u8 = 8
            }
            TftCutsceneCamVfxClip {
                TriggerTime: f32 = 5.1
                Duration: f32 = 20
                BlackboardVfxSource: string = "IntroProp"
                effectKey: string = "TFT_T1ESports_Props_Skin02_Intro_VFX_End"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                VisibleFilter: u32 = 1
                0x4935e06f: bool = true
                priority: u32 = 8
            }
            TftCutscenePostFxClip {
                TriggerTime: f32 = 4.1
                Duration: f32 = 1.5
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                BlendInTime: f32 = 0.8
                BlendOutTime: f32 = 0.15
                effectKey: string = "T1ESports_Intro_RadialBlur"
                BlackboardEffectSource: string = "IntroProp"
                VisibleFilter: u32 = 1
            }
            TftCutscenePosVfxClip {
                TriggerTime: f32 = 5
                Duration: f32 = 2
                BlackboardVfxSource: string = "IntroProp"
                effectKey: string = "TFT_T1ESports_Props_Skin02_Intro_VFX_Logolight"
                0x6230e799: string = "ArenaPos"
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                0x82ea4a57: bool = true
                priority: u32 = 1
                HideWhenNotViewed: bool = true
            }
            0xd0da4932 {
                Duration: f32 = 2.3
                BlackboardOffsetPosition: string = "MapPos"
                AssociatedPlayers: list2[string] = { "Player" }
                Overrides: list2[embed] = {
                    TftCutsceneCamOverrideEntry {
                        ValueStart: f32 = 3193.3401
                        ValueEnd: f32 = 3109.5
                        OverrideType: u32 = 1
                        ValueEndType: u32 = 1
                    }
                }
                TriggerTime: f32 = 2.3
                VisibleFilter: u32 = 1
            }
            TftCutsceneObjVfxClip {
                TriggerTime: f32 = 999999
                Duration: f32 = 6
                BlackboardVfxSource: string = "IntroPropProxy"
                effectKey: string = "TFT_SpiritBlossom_Env_Intro_Env"
                BlackboardTargetObject: string = "IntroPropProxy"
                BlackboardAssociatedPlayers: list2[string] = { "Player" }
                TargetBone: string = "Root"
                HideWhenNotViewed: bool = true
                0x30c747df: bool = true
            }
            TftCutsceneColorFxClip {
                TriggerTime: f32 = 3.9
                Duration: f32 = 0.6
                BlackboardAssociatedPlayers: list2[string] = { "Player", "PlayerTarget" }
                VisibleFilter: u32 = 2
                BlendInTime: f32 = 0.3
                BlendOutTime: f32 = 0.3
                Color: rgba = { 10, 10, 10, 255 }
                priority: u32 = 10
            }
        }
        # initializer: pointer variants seen: TftCutsceneArenaIntroInitializer, TftCutsceneArenaIntroAllPlayersInitializer
        initializer: pointer = TftCutsceneArenaIntroInitializer {
            LocatorBlackboardName: string = "IntroPos"
            CutscenePositionLocatorName: string = "FinisherLocator"
            ArenaLocatorBlackboardName: string = "ArenaPos"
            ArenaPositionLocatorName: string = "IslandLocator"
            ArenaOwnerBlackboardName: string = "Player"
            PropNames: list2[embed] = {
                TftCutsceneAddMapProp {
                    MapPropName: string = "IntroProp"
                    BlackboardName: string = "IntroProp"
                }
            }
            IsLocatorArenaSpecific: bool = true
        }
    }
    0x34b2d03a = NavGridConfig {
        TerrainConfig: link = 0xeacd09ee
        RegionGroups: list2[embed] = {
            NavGridRegionGroupDefinition {
                groupName: string = "Music"
                IsGameplayGroup: bool = true
                tags: list2[embed] = {
                    NavGridRegionTagDefinition {
                        name: string = "Ground"
                        Color: rgba = { 0, 150, 255, 255 }
                    }
                }
            }
        }
    }
    0xeacd09ee = NavGridTerrainConfig {
        tags: list2[embed] = {
            NavGridTerrainTagDefinition {
                name: hash = 0xecaf27d0
                Color: rgba = { 0, 255, 0, 255 }
                flags: u16 = 2
            }
        }
    }
    0x7e19de0c = MapPointLightType {
        lightColor: vec4 = { 0.495, 0.7876, 0.923, 1 }
        radius: f32 = 650
        Impact: u8 = 1
        castStaticShadows: bool = false
        HdrScale: f32 = 1
    }
    0xd2a6e8cc = MapPointLightType {
        lightColor: vec4 = { 0.495, 0.7876, 0.923, 1 }
        radius: f32 = 650
        Impact: u8 = 1
        castStaticShadows: bool = false
        HdrScale: f32 = 1
    }
    0x45dda18a = MapPointLightType {
        lightColor: vec4 = { 0.495, 0.7876, 0.923, 1 }
        radius: f32 = 650
        Impact: u8 = 1
        castStaticShadows: bool = false
        HdrScale: f32 = 1
    }
    "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell" = SpellObject {
        ObjectName: string = "TFTDebug_ShadowArmy_Carry1Spell"
        objectPath: hash = "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell"
        mScriptName: string = "TFTDebug_ShadowArmy_Carry1Spell"
        mSpell: pointer = SpellDataResource {
            mAffectsTypeFlags: u32 = 6154
            DataValues: list2[embed] = {
                SpellDataValue {
                    name: string = "PhysicalDamage"
                    values: list[f32] = { 210, 315, 475 }
                }
            }
            mSpellCalculations: map[hash,pointer] = {
                "ModifiedPhysicalDamage" = GameCalculation {
                    mSimpleTooltipCalculationDisplay: u8 = 5
                    mExpandedTooltipCalculationDisplay: u8 = 5
                    mFormulaParts: list[pointer] = {
                        SubPartScaledProportionalToStat {
                            mSubpart: pointer = NamedDataValueCalculationPart {
                                mDataValue: hash = "PhysicalDamage"
                            }
                            mRatio: f32 = 1
                            mStat: u8 = 3
                            mStyleTag: string = "noScale"
                            mStyleTagIfScaled: string = "scaleAP"
                        }
                        SumOfSubPartsCalculationPart {
                            mSubparts: list[pointer] = {
                                StatByCoefficientCalculationPart {
                                    mStat: u8 = 2
                                    mCoefficient: f32 = 1
                                }
                                SubPartScaledProportionalToStat {
                                    mSubpart: pointer = NamedDataValueCalculationPart {
                                        mDataValue: hash = "PhysicalDamage"
                                    }
                                    mRatio: f32 = 1
                                    mStat: u8 = 3
                                    mStyleTag: string = "noScale"
                                    mStyleTagIfScaled: string = "scaleAP"
                                }
                            }
                        }
                        StatByCoefficientCalculationPart {
                            mStat: u8 = 2
                            mCoefficient: f32 = 1
                        }
                    }
                    mDisplayAsPercent: bool = true
                }
            }
            mAnimationName: string = "Spell1"
            mCastTime: f32 = 0.25
            spellCastTime: f32 = 0.25
            spellTotalTime: f32 = 1
            canCastOrQueueWhileCasting: bool = true
            useAnimatorFramerate: bool = true
            bHaveHitEffect: bool = true
            CastRange: list[f32] = { 25000, 200, 2650 }
            castRangeValues: embed = 0x0a0eddc9 {
                values: list[f32] = { 25000, 0, 200 }
                0x0a3e0478: f32 = 25000
            }
            mMissileSpec: pointer = MissileSpecification {
                mMissileWidth: f32 = 60
                # movementComponent: pointer variants seen: FixedSpeedMovement, AcceleratingMovement, FixedTimeMovement, FixedSpeedSplineMovement, SyncCircleMovement, FixedTimeSplineMovement, CircleMovement
                movementComponent: pointer = FixedSpeedMovement {
                    mUseHeightOffsetAtEnd: bool = true
                    mTracksTarget: bool = false
                    mTargetBoneName: string = "C_buffbone_Glb_Center_Loc"
                    mSpeed: f32 = 2000
                    mTargetHeightAugment: f32 = 60
                    mOffsetInitialTargetHeight: f32 = 60
                    mStartBoneName: string = "Buffbone_Glb_Weapon_1"
                    mUseGroundHeightAtTarget: bool = false
                    mProjectTargetToCastRange: bool = true
                    mInferDirectionFromFacingIfNeeded: bool = false
                    mVisualsTrackHiddenTargets: bool = true
                    mStartDelay: f32 = 1
                }
                # heightSolver: pointer variants seen: BlendedLinearHeightSolver, FollowTerrainHeightSolver, GravityHeightSolver, SinusoidalHeightSolver, CurveTheDifferenceHeightSolver
                heightSolver: pointer = BlendedLinearHeightSolver {}
                # verticalFacing: pointer variants seen: VerticalFacingFaceTarget, VeritcalFacingMatchVelocity
                verticalFacing: pointer = VerticalFacingFaceTarget {}
                behaviors: list[pointer] = {
                    CastOnHit {
                        RollForCriticalHitResult: bool = true
                    }
                    DestroyOnHit {}
                    DestroyOnMovementComplete {
                        RenderParticlesAfterDestroy: bool = false
                        mDelay: i32 = 1
                    }
                    CastOnMovementComplete {
                        RollForCriticalHitResult: bool = true
                    }
                    0x91fd0920 {}
                    DestroyOnExitMap {}
                    DelayStart {
                        mDelayTime: f32 = 1.75
                    }
                    TriggerOnMovementComplete {}
                    ReturnToCasterOnMovementComplete {
                        # mOverrideSpec: pointer variants seen: FixedSpeedMovement, AcceleratingMovement
                        mOverrideSpec: pointer = FixedSpeedMovement {
                            mUseHeightOffsetAtEnd: bool = true
                            mTracksTarget: bool = false
                            mTargetBoneName: string = "C_buffbone_Glb_Center_Loc"
                            mSpeed: f32 = 2000
                            mTargetHeightAugment: f32 = 60
                            mOffsetInitialTargetHeight: f32 = 60
                            mStartBoneName: string = "Buffbone_Glb_Weapon_1"
                            mUseGroundHeightAtTarget: bool = false
                            mProjectTargetToCastRange: bool = true
                            mInferDirectionFromFacingIfNeeded: bool = false
                            mVisualsTrackHiddenTargets: bool = true
                            mStartDelay: f32 = 1
                        }
                    }
                }
                # visibilityComponent: pointer variants seen: Defaultvisibility, EnterFOWVisibility
                visibilityComponent: pointer = Defaultvisibility {
                    mTargetControlsVisibility: bool = true
                    mPerceptionBubbleRadius: f32 = 750
                    mVisibleToOwnerTeamOnly: bool = true
                }
            }
            mCastType: u32 = 3
            castFrame: f32 = 1.98
            mMissileEffectKey: hash = "TFTShadowArmyCarry_Mis"
            mLineWidth: f32 = 60
            mHitEffectOrientType: u32 = 2
            mHitEffectKey: hash = "TFTShadowArmyCarry_Spell_Tar"
            bHaveHitBone: bool = true
            mHitBoneName: string = "C_buffbone_Glb_Center_Loc"
            # mTargetingTypeData: pointer variants seen: direction, Self, TargetOrLocation, location, Area, Target
            mTargetingTypeData: pointer = direction {}
            mClientData: embed = SpellDataResourceClient {
                mTooltipData: pointer = TooltipInstanceSpell {
                    mObjectName: string = "TFTDebug_ShadowArmy_Carry1Spell"
                    mFormat: link = 0xfffee0e7
                    mLocKeys: map[string,string] = {
                        "keyName" = "Spell_TFTDebug_ShadowArmy_Carry_Name"
                        "keyTooltip" = "Spell_TFTDebug_ShadowArmy_Carry_Desc"
                        "keyName" = "Spell_TFTDebug_ShadowArmyTank_Name"
                    }
                    mLists: map[string,embed] = {
                        "LevelUp" = TooltipInstanceList {
                            levelCount: u32 = 3
                            Elements: list[embed] = {
                                TooltipInstanceListElement {
                                    type: string = "PhysicalDamage"
                                    nameOverride: string = "Spell_TFTDebug_ShadowArmy_CarrySpell_Damage"
                                    Style: u32 = 1
                                    Multiplier: f32 = 100
                                }
                            }
                        }
                    }
                    EnableExtendedTooltip: bool = false
                }
                mTargeterDefinitions: list[pointer] = {
                    TargeterDefinitionRange {
                        useCasterBoundingBox: option[bool] = false
                        hideWithLineIndicator: bool = true
                        centerLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        textureOrientation: u32 = 2
                    }
                    TargeterDefinitionLine {
                        endLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        lineStopsAtEndPosition: option[bool] = false
                        lineWidth: embed = FloatPerSpellLevel {
                            mPerLevelValues: list[f32] = { 250, 80, 1000 }
                            mValueType: u32 = 2
                        }
                        startLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        alwaysDraw: bool = true
                        arrowSize: f32 = 50
                        overrideBaseRange: embed = FloatPerSpellLevel {
                            mPerLevelValues: list[f32] = { 250, 80, 1000 }
                            mValueType: u32 = 2
                        }
                        maxAngle: f32 = 150
                    }
                    TargeterDefinitionAoe {
                        centerLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        textureRadiusOverrideName: file = 0xd7b6fcc058a2bc0b
                    }
                    TargeterDefinitionArc {}
                }
                mMissileTargeterDefinitions: list[pointer] = {
                    MissileAttachedTargetingDefinition {}
                }
            }
            CooldownTime: list[f32] = { 0, 1, 12 }
            Cooldown: embed = 0x0a0eddc9 {
                values: list[f32] = { 25000, 0, 200 }
                0x0a3e0478: f32 = 25000
            }
            castRadius: list[f32] = { 100, 210, 225 }
            castConeDistance: f32 = 100
            missileSpeed: f32 = 650
            mMissileEffectName: string = "DATA/Particles/SRU_Chaos_CM_BA_Mis.troy"
            mApplyMaterialOnHitSound: bool = true
            castRangeUseBoundingBoxes: bool = true
            mAffectsStatusFlags: u32 = 32
            mAlternateName: string = "DummyMeleePassive"
            flags: u32 = 4
            mCantCancelWhileWindingUp: bool = true
            mIsDisabledWhileDead: bool = false
            castRangeDisplayOverride: list[f32] = { 1050, 1, 1175 }
            mImgIconName: list[string] = { "ASSETS/Maps/Particles/TFT/Item_Icons/TFT14/TFT14_Augment_Syndicate_DummyWithAGun.dds", "DianaNew_Q_MoonsEdge.dds", "ASSETS/Maps/TFT/Icons/TFT14/TFT14_GigaGolem_SpellIcon.dds" }
            mIgnoreRangeCheck: bool = true
            mFloatVarsDecimals: list[i32] = { 0, 2 }
            selectionPriority: u32 = 1
            mCastingBreaksStealth: bool = true
            mProjectTargetToCastRange: bool = true
            alwaysSnapFacing: bool = true
            castConeAngle: f32 = 0
            SpellEventToAudioEventSuffix: map[u32,string] = {
                14 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
                13 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
                14 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
            }
            canCastWhileDisabled: bool = true
            mChannelIsInterruptedByDisables: bool = false
            mChannelIsInterruptedByAttacking: bool = false
            mMinimapIconDisplayFlag: u16 = 0
            mDimensionBehavior: u8 = 1
            castRadiusSecondary: list[f32] = { 425 }
            mSpellCooldownOrSealedQueueThreshold: option[f32] = 0
            cannotBeSuppressed: bool = true
            mSpellTags: list[string] = { "Trait_Ultimate", "Trait_NonPrimaryAttack" }
            luaOnMissileUpdateDistanceInterval: f32 = 150
            mEffectAmount: list[embed] = {
                SpellEffectAmount {
                    value: list[f32] = { 40, 90, 140 }
                }
            }
            mLookAtPolicy: u32 = 0
            mCoefficient: f32 = 0.6
            mUpdateRotationWhenCasting: bool = true
            mShowChannelBar: bool = false
            mRollForCriticalHit: bool = true
            manaUiOverride: list[f32] = { 0 }
            mUseAutoattackCastTimeData: pointer = UseAutoattackCastTimeData {}
            mSpellRevealsChampion: bool = false
            mCanMoveWhileChanneling: bool = true
            mPlatformSpellInfo: embed = PlatformSpellInfo {
                mGameModes: list[string] = { "TFT", "CLASSIC", "ODIN" }
                mAvatarLevelRequired: i32 = 1
                mSpellID: i32 = 19
                mPlatformEnabled: bool = true
            }
            mDoNotNeedToFaceTarget: bool = true
            mBelongsToAvatar: bool = true
            mRequiredUnitTags: embed = ObjectTags {
                mObjectTagList: list2[hash] = { "champion" }
            }
            mDoesntBreakChannels: bool = true
            mParticleStartOffset: vec3 = { 0, 0, 200 }
            mIsDelayedByCastLocked: bool = true
            mMinimapIconRotation: bool = true
            MissileEffectMaxTurnSpeedDegreesPerSecond: f32 = 60
            MissileEffectMaximumAngleDegrees: f32 = 180
            mAIData: embed = AISpellData {
                mSpeed: f32 = 1
            }
        }
        mBuff: pointer = BuffData {
            mDescription: string = "game_buff_tooltip_NullLance"
        }
    }
    "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1BasicAttack" = SpellObject {
        ObjectName: string = "TFTDebug_ShadowArmy_Carry1Spell"
        objectPath: hash = "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell"
        mScriptName: string = "TFTDebug_ShadowArmy_Carry1Spell"
        mSpell: pointer = SpellDataResource {
            mAffectsTypeFlags: u32 = 6154
            DataValues: list2[embed] = {
                SpellDataValue {
                    name: string = "PhysicalDamage"
                    values: list[f32] = { 210, 315, 475 }
                }
            }
            mSpellCalculations: map[hash,pointer] = {
                "ModifiedPhysicalDamage" = GameCalculation {
                    mSimpleTooltipCalculationDisplay: u8 = 5
                    mExpandedTooltipCalculationDisplay: u8 = 5
                    mFormulaParts: list[pointer] = {
                        SubPartScaledProportionalToStat {
                            mSubpart: pointer = NamedDataValueCalculationPart {
                                mDataValue: hash = "PhysicalDamage"
                            }
                            mRatio: f32 = 1
                            mStat: u8 = 3
                            mStyleTag: string = "noScale"
                            mStyleTagIfScaled: string = "scaleAP"
                        }
                        SumOfSubPartsCalculationPart {
                            mSubparts: list[pointer] = {
                                StatByCoefficientCalculationPart {
                                    mStat: u8 = 2
                                    mCoefficient: f32 = 1
                                }
                                SubPartScaledProportionalToStat {
                                    mSubpart: pointer = NamedDataValueCalculationPart {
                                        mDataValue: hash = "PhysicalDamage"
                                    }
                                    mRatio: f32 = 1
                                    mStat: u8 = 3
                                    mStyleTag: string = "noScale"
                                    mStyleTagIfScaled: string = "scaleAP"
                                }
                            }
                        }
                        StatByCoefficientCalculationPart {
                            mStat: u8 = 2
                            mCoefficient: f32 = 1
                        }
                    }
                    mDisplayAsPercent: bool = true
                }
            }
            mAnimationName: string = "Spell1"
            mCastTime: f32 = 0.25
            spellCastTime: f32 = 0.25
            spellTotalTime: f32 = 1
            canCastOrQueueWhileCasting: bool = true
            useAnimatorFramerate: bool = true
            bHaveHitEffect: bool = true
            CastRange: list[f32] = { 25000, 200, 2650 }
            castRangeValues: embed = 0x0a0eddc9 {
                values: list[f32] = { 25000, 0, 200 }
                0x0a3e0478: f32 = 25000
            }
            mMissileSpec: pointer = MissileSpecification {
                mMissileWidth: f32 = 60
                # movementComponent: pointer variants seen: FixedSpeedMovement, AcceleratingMovement, FixedTimeMovement, FixedSpeedSplineMovement, SyncCircleMovement, FixedTimeSplineMovement, CircleMovement
                movementComponent: pointer = FixedSpeedMovement {
                    mUseHeightOffsetAtEnd: bool = true
                    mTracksTarget: bool = false
                    mTargetBoneName: string = "C_buffbone_Glb_Center_Loc"
                    mSpeed: f32 = 2000
                    mTargetHeightAugment: f32 = 60
                    mOffsetInitialTargetHeight: f32 = 60
                    mStartBoneName: string = "Buffbone_Glb_Weapon_1"
                    mUseGroundHeightAtTarget: bool = false
                    mProjectTargetToCastRange: bool = true
                    mInferDirectionFromFacingIfNeeded: bool = false
                    mVisualsTrackHiddenTargets: bool = true
                    mStartDelay: f32 = 1
                }
                # heightSolver: pointer variants seen: BlendedLinearHeightSolver, FollowTerrainHeightSolver, GravityHeightSolver, SinusoidalHeightSolver, CurveTheDifferenceHeightSolver
                heightSolver: pointer = BlendedLinearHeightSolver {}
                # verticalFacing: pointer variants seen: VerticalFacingFaceTarget, VeritcalFacingMatchVelocity
                verticalFacing: pointer = VerticalFacingFaceTarget {}
                behaviors: list[pointer] = {
                    CastOnHit {
                        RollForCriticalHitResult: bool = true
                    }
                    DestroyOnHit {}
                    DestroyOnMovementComplete {
                        RenderParticlesAfterDestroy: bool = false
                        mDelay: i32 = 1
                    }
                    CastOnMovementComplete {
                        RollForCriticalHitResult: bool = true
                    }
                    0x91fd0920 {}
                    DestroyOnExitMap {}
                    DelayStart {
                        mDelayTime: f32 = 1.75
                    }
                    TriggerOnMovementComplete {}
                    ReturnToCasterOnMovementComplete {
                        # mOverrideSpec: pointer variants seen: FixedSpeedMovement, AcceleratingMovement
                        mOverrideSpec: pointer = FixedSpeedMovement {
                            mUseHeightOffsetAtEnd: bool = true
                            mTracksTarget: bool = false
                            mTargetBoneName: string = "C_buffbone_Glb_Center_Loc"
                            mSpeed: f32 = 2000
                            mTargetHeightAugment: f32 = 60
                            mOffsetInitialTargetHeight: f32 = 60
                            mStartBoneName: string = "Buffbone_Glb_Weapon_1"
                            mUseGroundHeightAtTarget: bool = false
                            mProjectTargetToCastRange: bool = true
                            mInferDirectionFromFacingIfNeeded: bool = false
                            mVisualsTrackHiddenTargets: bool = true
                            mStartDelay: f32 = 1
                        }
                    }
                }
                # visibilityComponent: pointer variants seen: Defaultvisibility, EnterFOWVisibility
                visibilityComponent: pointer = Defaultvisibility {
                    mTargetControlsVisibility: bool = true
                    mPerceptionBubbleRadius: f32 = 750
                    mVisibleToOwnerTeamOnly: bool = true
                }
            }
            mCastType: u32 = 3
            castFrame: f32 = 1.98
            mMissileEffectKey: hash = "TFTShadowArmyCarry_Mis"
            mLineWidth: f32 = 60
            mHitEffectOrientType: u32 = 2
            mHitEffectKey: hash = "TFTShadowArmyCarry_Spell_Tar"
            bHaveHitBone: bool = true
            mHitBoneName: string = "C_buffbone_Glb_Center_Loc"
            # mTargetingTypeData: pointer variants seen: direction, Self, TargetOrLocation, location, Area, Target
            mTargetingTypeData: pointer = direction {}
            mClientData: embed = SpellDataResourceClient {
                mTooltipData: pointer = TooltipInstanceSpell {
                    mObjectName: string = "TFTDebug_ShadowArmy_Carry1Spell"
                    mFormat: link = 0xfffee0e7
                    mLocKeys: map[string,string] = {
                        "keyName" = "Spell_TFTDebug_ShadowArmy_Carry_Name"
                        "keyTooltip" = "Spell_TFTDebug_ShadowArmy_Carry_Desc"
                        "keyName" = "Spell_TFTDebug_ShadowArmyTank_Name"
                    }
                    mLists: map[string,embed] = {
                        "LevelUp" = TooltipInstanceList {
                            levelCount: u32 = 3
                            Elements: list[embed] = {
                                TooltipInstanceListElement {
                                    type: string = "PhysicalDamage"
                                    nameOverride: string = "Spell_TFTDebug_ShadowArmy_CarrySpell_Damage"
                                    Style: u32 = 1
                                    Multiplier: f32 = 100
                                }
                            }
                        }
                    }
                    EnableExtendedTooltip: bool = false
                }
                mTargeterDefinitions: list[pointer] = {
                    TargeterDefinitionRange {
                        useCasterBoundingBox: option[bool] = false
                        hideWithLineIndicator: bool = true
                        centerLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        textureOrientation: u32 = 2
                    }
                    TargeterDefinitionLine {
                        endLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        lineStopsAtEndPosition: option[bool] = false
                        lineWidth: embed = FloatPerSpellLevel {
                            mPerLevelValues: list[f32] = { 250, 80, 1000 }
                            mValueType: u32 = 2
                        }
                        startLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        alwaysDraw: bool = true
                        arrowSize: f32 = 50
                        overrideBaseRange: embed = FloatPerSpellLevel {
                            mPerLevelValues: list[f32] = { 250, 80, 1000 }
                            mValueType: u32 = 2
                        }
                        maxAngle: f32 = 150
                    }
                    TargeterDefinitionAoe {
                        centerLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        textureRadiusOverrideName: file = 0xd7b6fcc058a2bc0b
                    }
                    TargeterDefinitionArc {}
                }
                mMissileTargeterDefinitions: list[pointer] = {
                    MissileAttachedTargetingDefinition {}
                }
            }
            CooldownTime: list[f32] = { 0, 1, 12 }
            Cooldown: embed = 0x0a0eddc9 {
                values: list[f32] = { 25000, 0, 200 }
                0x0a3e0478: f32 = 25000
            }
            castRadius: list[f32] = { 100, 210, 225 }
            castConeDistance: f32 = 100
            missileSpeed: f32 = 650
            mMissileEffectName: string = "DATA/Particles/SRU_Chaos_CM_BA_Mis.troy"
            mApplyMaterialOnHitSound: bool = true
            castRangeUseBoundingBoxes: bool = true
            mAffectsStatusFlags: u32 = 32
            mAlternateName: string = "DummyMeleePassive"
            flags: u32 = 4
            mCantCancelWhileWindingUp: bool = true
            mIsDisabledWhileDead: bool = false
            castRangeDisplayOverride: list[f32] = { 1050, 1, 1175 }
            mImgIconName: list[string] = { "ASSETS/Maps/Particles/TFT/Item_Icons/TFT14/TFT14_Augment_Syndicate_DummyWithAGun.dds", "DianaNew_Q_MoonsEdge.dds", "ASSETS/Maps/TFT/Icons/TFT14/TFT14_GigaGolem_SpellIcon.dds" }
            mIgnoreRangeCheck: bool = true
            mFloatVarsDecimals: list[i32] = { 0, 2 }
            selectionPriority: u32 = 1
            mCastingBreaksStealth: bool = true
            mProjectTargetToCastRange: bool = true
            alwaysSnapFacing: bool = true
            castConeAngle: f32 = 0
            SpellEventToAudioEventSuffix: map[u32,string] = {
                14 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
                13 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
                14 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
            }
            canCastWhileDisabled: bool = true
            mChannelIsInterruptedByDisables: bool = false
            mChannelIsInterruptedByAttacking: bool = false
            mMinimapIconDisplayFlag: u16 = 0
            mDimensionBehavior: u8 = 1
            castRadiusSecondary: list[f32] = { 425 }
            mSpellCooldownOrSealedQueueThreshold: option[f32] = 0
            cannotBeSuppressed: bool = true
            mSpellTags: list[string] = { "Trait_Ultimate", "Trait_NonPrimaryAttack" }
            luaOnMissileUpdateDistanceInterval: f32 = 150
            mEffectAmount: list[embed] = {
                SpellEffectAmount {
                    value: list[f32] = { 40, 90, 140 }
                }
            }
            mLookAtPolicy: u32 = 0
            mCoefficient: f32 = 0.6
            mUpdateRotationWhenCasting: bool = true
            mShowChannelBar: bool = false
            mRollForCriticalHit: bool = true
            manaUiOverride: list[f32] = { 0 }
            mUseAutoattackCastTimeData: pointer = UseAutoattackCastTimeData {}
            mSpellRevealsChampion: bool = false
            mCanMoveWhileChanneling: bool = true
            mPlatformSpellInfo: embed = PlatformSpellInfo {
                mGameModes: list[string] = { "TFT", "CLASSIC", "ODIN" }
                mAvatarLevelRequired: i32 = 1
                mSpellID: i32 = 19
                mPlatformEnabled: bool = true
            }
            mDoNotNeedToFaceTarget: bool = true
            mBelongsToAvatar: bool = true
            mRequiredUnitTags: embed = ObjectTags {
                mObjectTagList: list2[hash] = { "champion" }
            }
            mDoesntBreakChannels: bool = true
            mParticleStartOffset: vec3 = { 0, 0, 200 }
            mIsDelayedByCastLocked: bool = true
            mMinimapIconRotation: bool = true
            MissileEffectMaxTurnSpeedDegreesPerSecond: f32 = 60
            MissileEffectMaximumAngleDegrees: f32 = 180
            mAIData: embed = AISpellData {
                mSpeed: f32 = 1
            }
        }
        mBuff: pointer = BuffData {
            mDescription: string = "game_buff_tooltip_NullLance"
        }
    }
    "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1CritAttack" = SpellObject {
        ObjectName: string = "TFTDebug_ShadowArmy_Carry1Spell"
        objectPath: hash = "Characters/TFTDebug_ShadowArmy_Carry1/Spells/TFTDebug_ShadowArmy_Carry1Spell"
        mScriptName: string = "TFTDebug_ShadowArmy_Carry1Spell"
        mSpell: pointer = SpellDataResource {
            mAffectsTypeFlags: u32 = 6154
            DataValues: list2[embed] = {
                SpellDataValue {
                    name: string = "PhysicalDamage"
                    values: list[f32] = { 210, 315, 475 }
                }
            }
            mSpellCalculations: map[hash,pointer] = {
                "ModifiedPhysicalDamage" = GameCalculation {
                    mSimpleTooltipCalculationDisplay: u8 = 5
                    mExpandedTooltipCalculationDisplay: u8 = 5
                    mFormulaParts: list[pointer] = {
                        SubPartScaledProportionalToStat {
                            mSubpart: pointer = NamedDataValueCalculationPart {
                                mDataValue: hash = "PhysicalDamage"
                            }
                            mRatio: f32 = 1
                            mStat: u8 = 3
                            mStyleTag: string = "noScale"
                            mStyleTagIfScaled: string = "scaleAP"
                        }
                        SumOfSubPartsCalculationPart {
                            mSubparts: list[pointer] = {
                                StatByCoefficientCalculationPart {
                                    mStat: u8 = 2
                                    mCoefficient: f32 = 1
                                }
                                SubPartScaledProportionalToStat {
                                    mSubpart: pointer = NamedDataValueCalculationPart {
                                        mDataValue: hash = "PhysicalDamage"
                                    }
                                    mRatio: f32 = 1
                                    mStat: u8 = 3
                                    mStyleTag: string = "noScale"
                                    mStyleTagIfScaled: string = "scaleAP"
                                }
                            }
                        }
                        StatByCoefficientCalculationPart {
                            mStat: u8 = 2
                            mCoefficient: f32 = 1
                        }
                    }
                    mDisplayAsPercent: bool = true
                }
            }
            mAnimationName: string = "Spell1"
            mCastTime: f32 = 0.25
            spellCastTime: f32 = 0.25
            spellTotalTime: f32 = 1
            canCastOrQueueWhileCasting: bool = true
            useAnimatorFramerate: bool = true
            bHaveHitEffect: bool = true
            CastRange: list[f32] = { 25000, 200, 2650 }
            castRangeValues: embed = 0x0a0eddc9 {
                values: list[f32] = { 25000, 0, 200 }
                0x0a3e0478: f32 = 25000
            }
            mMissileSpec: pointer = MissileSpecification {
                mMissileWidth: f32 = 60
                # movementComponent: pointer variants seen: FixedSpeedMovement, AcceleratingMovement, FixedTimeMovement, FixedSpeedSplineMovement, SyncCircleMovement, FixedTimeSplineMovement, CircleMovement
                movementComponent: pointer = FixedSpeedMovement {
                    mUseHeightOffsetAtEnd: bool = true
                    mTracksTarget: bool = false
                    mTargetBoneName: string = "C_buffbone_Glb_Center_Loc"
                    mSpeed: f32 = 2000
                    mTargetHeightAugment: f32 = 60
                    mOffsetInitialTargetHeight: f32 = 60
                    mStartBoneName: string = "Buffbone_Glb_Weapon_1"
                    mUseGroundHeightAtTarget: bool = false
                    mProjectTargetToCastRange: bool = true
                    mInferDirectionFromFacingIfNeeded: bool = false
                    mVisualsTrackHiddenTargets: bool = true
                    mStartDelay: f32 = 1
                }
                # heightSolver: pointer variants seen: BlendedLinearHeightSolver, FollowTerrainHeightSolver, GravityHeightSolver, SinusoidalHeightSolver, CurveTheDifferenceHeightSolver
                heightSolver: pointer = BlendedLinearHeightSolver {}
                # verticalFacing: pointer variants seen: VerticalFacingFaceTarget, VeritcalFacingMatchVelocity
                verticalFacing: pointer = VerticalFacingFaceTarget {}
                behaviors: list[pointer] = {
                    CastOnHit {
                        RollForCriticalHitResult: bool = true
                    }
                    DestroyOnHit {}
                    DestroyOnMovementComplete {
                        RenderParticlesAfterDestroy: bool = false
                        mDelay: i32 = 1
                    }
                    CastOnMovementComplete {
                        RollForCriticalHitResult: bool = true
                    }
                    0x91fd0920 {}
                    DestroyOnExitMap {}
                    DelayStart {
                        mDelayTime: f32 = 1.75
                    }
                    TriggerOnMovementComplete {}
                    ReturnToCasterOnMovementComplete {
                        # mOverrideSpec: pointer variants seen: FixedSpeedMovement, AcceleratingMovement
                        mOverrideSpec: pointer = FixedSpeedMovement {
                            mUseHeightOffsetAtEnd: bool = true
                            mTracksTarget: bool = false
                            mTargetBoneName: string = "C_buffbone_Glb_Center_Loc"
                            mSpeed: f32 = 2000
                            mTargetHeightAugment: f32 = 60
                            mOffsetInitialTargetHeight: f32 = 60
                            mStartBoneName: string = "Buffbone_Glb_Weapon_1"
                            mUseGroundHeightAtTarget: bool = false
                            mProjectTargetToCastRange: bool = true
                            mInferDirectionFromFacingIfNeeded: bool = false
                            mVisualsTrackHiddenTargets: bool = true
                            mStartDelay: f32 = 1
                        }
                    }
                }
                # visibilityComponent: pointer variants seen: Defaultvisibility, EnterFOWVisibility
                visibilityComponent: pointer = Defaultvisibility {
                    mTargetControlsVisibility: bool = true
                    mPerceptionBubbleRadius: f32 = 750
                    mVisibleToOwnerTeamOnly: bool = true
                }
            }
            mCastType: u32 = 3
            castFrame: f32 = 1.98
            mMissileEffectKey: hash = "TFTShadowArmyCarry_Mis"
            mLineWidth: f32 = 60
            mHitEffectOrientType: u32 = 2
            mHitEffectKey: hash = "TFTShadowArmyCarry_Spell_Tar"
            bHaveHitBone: bool = true
            mHitBoneName: string = "C_buffbone_Glb_Center_Loc"
            # mTargetingTypeData: pointer variants seen: direction, Self, TargetOrLocation, location, Area, Target
            mTargetingTypeData: pointer = direction {}
            mClientData: embed = SpellDataResourceClient {
                mTooltipData: pointer = TooltipInstanceSpell {
                    mObjectName: string = "TFTDebug_ShadowArmy_Carry1Spell"
                    mFormat: link = 0xfffee0e7
                    mLocKeys: map[string,string] = {
                        "keyName" = "Spell_TFTDebug_ShadowArmy_Carry_Name"
                        "keyTooltip" = "Spell_TFTDebug_ShadowArmy_Carry_Desc"
                        "keyName" = "Spell_TFTDebug_ShadowArmyTank_Name"
                    }
                    mLists: map[string,embed] = {
                        "LevelUp" = TooltipInstanceList {
                            levelCount: u32 = 3
                            Elements: list[embed] = {
                                TooltipInstanceListElement {
                                    type: string = "PhysicalDamage"
                                    nameOverride: string = "Spell_TFTDebug_ShadowArmy_CarrySpell_Damage"
                                    Style: u32 = 1
                                    Multiplier: f32 = 100
                                }
                            }
                        }
                    }
                    EnableExtendedTooltip: bool = false
                }
                mTargeterDefinitions: list[pointer] = {
                    TargeterDefinitionRange {
                        useCasterBoundingBox: option[bool] = false
                        hideWithLineIndicator: bool = true
                        centerLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        textureOrientation: u32 = 2
                    }
                    TargeterDefinitionLine {
                        endLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        lineStopsAtEndPosition: option[bool] = false
                        lineWidth: embed = FloatPerSpellLevel {
                            mPerLevelValues: list[f32] = { 250, 80, 1000 }
                            mValueType: u32 = 2
                        }
                        startLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        alwaysDraw: bool = true
                        arrowSize: f32 = 50
                        overrideBaseRange: embed = FloatPerSpellLevel {
                            mPerLevelValues: list[f32] = { 250, 80, 1000 }
                            mValueType: u32 = 2
                        }
                        maxAngle: f32 = 150
                    }
                    TargeterDefinitionAoe {
                        centerLocator: embed = DrawablePositionLocator {
                            basePosition: u32 = 3
                            orientationType: u32 = 2
                            distanceOffset: f32 = 500
                            angleOffsetRadian: f32 = 45
                        }
                        textureRadiusOverrideName: file = 0xd7b6fcc058a2bc0b
                    }
                    TargeterDefinitionArc {}
                }
                mMissileTargeterDefinitions: list[pointer] = {
                    MissileAttachedTargetingDefinition {}
                }
            }
            CooldownTime: list[f32] = { 0, 1, 12 }
            Cooldown: embed = 0x0a0eddc9 {
                values: list[f32] = { 25000, 0, 200 }
                0x0a3e0478: f32 = 25000
            }
            castRadius: list[f32] = { 100, 210, 225 }
            castConeDistance: f32 = 100
            missileSpeed: f32 = 650
            mMissileEffectName: string = "DATA/Particles/SRU_Chaos_CM_BA_Mis.troy"
            mApplyMaterialOnHitSound: bool = true
            castRangeUseBoundingBoxes: bool = true
            mAffectsStatusFlags: u32 = 32
            mAlternateName: string = "DummyMeleePassive"
            flags: u32 = 4
            mCantCancelWhileWindingUp: bool = true
            mIsDisabledWhileDead: bool = false
            castRangeDisplayOverride: list[f32] = { 1050, 1, 1175 }
            mImgIconName: list[string] = { "ASSETS/Maps/Particles/TFT/Item_Icons/TFT14/TFT14_Augment_Syndicate_DummyWithAGun.dds", "DianaNew_Q_MoonsEdge.dds", "ASSETS/Maps/TFT/Icons/TFT14/TFT14_GigaGolem_SpellIcon.dds" }
            mIgnoreRangeCheck: bool = true
            mFloatVarsDecimals: list[i32] = { 0, 2 }
            selectionPriority: u32 = 1
            mCastingBreaksStealth: bool = true
            mProjectTargetToCastRange: bool = true
            alwaysSnapFacing: bool = true
            castConeAngle: f32 = 0
            SpellEventToAudioEventSuffix: map[u32,string] = {
                14 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
                13 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
                14 = "Play_sfx_trait_tft17_AnimaSquadItem_GuidingHex_hit"
            }
            canCastWhileDisabled: bool = true
            mChannelIsInterruptedByDisables: bool = false
            mChannelIsInterruptedByAttacking: bool = false
            mMinimapIconDisplayFlag: u16 = 0
            mDimensionBehavior: u8 = 1
            castRadiusSecondary: list[f32] = { 425 }
            mSpellCooldownOrSealedQueueThreshold: option[f32] = 0
            cannotBeSuppressed: bool = true
            mSpellTags: list[string] = { "Trait_Ultimate", "Trait_NonPrimaryAttack" }
            luaOnMissileUpdateDistanceInterval: f32 = 150
            mEffectAmount: list[embed] = {
                SpellEffectAmount {
                    value: list[f32] = { 40, 90, 140 }
                }
            }
            mLookAtPolicy: u32 = 0
            mCoefficient: f32 = 0.6
            mUpdateRotationWhenCasting: bool = true
            mShowChannelBar: bool = false
            mRollForCriticalHit: bool = true
            manaUiOverride: list[f32] = { 0 }
            mUseAutoattackCastTimeData: pointer = UseAutoattackCastTimeData {}
            mSpellRevealsChampion: bool = false
            mCanMoveWhileChanneling: bool = true
            mPlatformSpellInfo: embed = PlatformSpellInfo {
                mGameModes: list[string] = { "TFT", "CLASSIC", "ODIN" }
                mAvatarLevelRequired: i32 = 1
                mSpellID: i32 = 19
                mPlatformEnabled: bool = true
            }
            mDoNotNeedToFaceTarget: bool = true
            mBelongsToAvatar: bool = true
            mRequiredUnitTags: embed = ObjectTags {
                mObjectTagList: list2[hash] = { "champion" }
            }
            mDoesntBreakChannels: bool = true
            mParticleStartOffset: vec3 = { 0, 0, 200 }
            mIsDelayedByCastLocked: bool = true
            mMinimapIconRotation: bool = true
            MissileEffectMaxTurnSpeedDegreesPerSecond: f32 = 60
            MissileEffectMaximumAngleDegrees: f32 = 180
            mAIData: embed = AISpellData {
                mSpeed: f32 = 1
            }
        }
        mBuff: pointer = BuffData {
            mDescription: string = "game_buff_tooltip_NullLance"
        }
    }
    "Characters/TFTDebug_ShadowArmy_Carry2/Skins/Root" = TftSkinCharacterDataProperties {
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = { "SightWardSkin140", "TFT_GoldMine", "TFT_GoldMineSkin02" }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "SightWard_Skin140"
                    bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                    Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                    voiceOver: bool = true
                }
            }
        }
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/TFT_GoldMine/Animations/Skin13"
        }
        healthBarData: embed = CharacterHealthBarDataRecord {
            hpPerTick: f32 = 1
            unitHealthBarStyle: u8 = 15
            showWhileUntargetable: bool = true
            AlphaOutWhileUntargetable: bool = false
        }
        objectPath: hash = "Characters/TFTDebug_ShadowArmy_Carry2/Skins/Root"
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skl"
            simpleSkin: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skn"
            texture: file = 0x43537bd0f3b684e6
            SkinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            castShadows: bool = false
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            Material: link = "Characters/TFT4_LunarRevel_Boat/Skins/Skin0/Materials/Diffuse_Alpha_inst"
            boundingCylinderRadius: f32 = 300
            boundingCylinderHeight: f32 = 300
            initialSubmeshToHide: string = "Hologram_Temp_A_MAT"
            materialOverride: list[embed] = {
                SkinMeshDataProperties_MaterialOverride {
                    Material: link = "Characters/TFT_Choncc_Props/Skins/Skin3/Materials/ArtToys_Red_Mat"
                    Submesh: string = "ArtToys_Body"
                    texture: file = 0x3e2aa79fc292a36f
                }
            }
            submeshRenderOrder: string = "Home Face_A Face_B Face_C Face_D"
            overrideBoundingBox: option[vec3] = { 2000, 200, 2000 }
            EmitterSubmeshAvatarToHide: string = "Eyes Mouth"
            initialSubmeshShadowsToHide: string = "Phiz_A Baby Scissors Phiz_B Needles_A Baguette_A CakeA Omelerice Smears Needles_B Needles_D Needles_C Ribbon"
            rigPoseModifierData: list[pointer] = {
                ConformToPathRigPoseModifierData {
                    mStartingJointName: hash = "tail1"
                    mEndingJointName: hash = "tail4"
                    mDefaultMaskName: hash = 0x7136e1bc
                    mMaxBoneAngle: f32 = 45
                    mDampingValue: f32 = 30
                    mVelMultiplier: f32 = -0.25
                }
            }
            fresnelColor: rgba = { 17, 150, 2, 255 }
            ReducedBoneSkinning: bool = true
            InitialSubmeshAvatarToHide: string = "Eye_A Eye_B Screen_B"
            materialController: pointer = 0xeaf8e31e {}
            brushAlphaOverride: f32 = 0.6
        }
        iconSquare: option[file] = 0x33230a4aafe5ac1d
        mResourceResolver: link = "Characters/TFTDebug_ShadowArmy_Tank5/Skins/Skin0/Resources"
        mAdditionalResourceResolvers: list[link] = { "Maps/Shipping/Map22/MapSkins/Default/Resources" }
        championSkinName: string = "TFT_Set15Carousel_Props"
        armorMaterial: string = "Metal"
        emoteBuffbone: string = ""
        godrayFXbone: string = ""
    }
    "Characters/TFTDebug_ShadowArmy_Tank5/Skins/Skin0" = TftSkinCharacterDataProperties {
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = { "SightWardSkin140", "TFT_GoldMine", "TFT_GoldMineSkin02" }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "SightWard_Skin140"
                    bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                    Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                    voiceOver: bool = true
                }
            }
        }
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/TFT_GoldMine/Animations/Skin13"
        }
        healthBarData: embed = CharacterHealthBarDataRecord {
            hpPerTick: f32 = 1
            unitHealthBarStyle: u8 = 15
            showWhileUntargetable: bool = true
            AlphaOutWhileUntargetable: bool = false
        }
        objectPath: hash = "Characters/TFTDebug_ShadowArmy_Carry2/Skins/Root"
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skl"
            simpleSkin: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skn"
            texture: file = 0x43537bd0f3b684e6
            SkinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            castShadows: bool = false
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            Material: link = "Characters/TFT4_LunarRevel_Boat/Skins/Skin0/Materials/Diffuse_Alpha_inst"
            boundingCylinderRadius: f32 = 300
            boundingCylinderHeight: f32 = 300
            initialSubmeshToHide: string = "Hologram_Temp_A_MAT"
            materialOverride: list[embed] = {
                SkinMeshDataProperties_MaterialOverride {
                    Material: link = "Characters/TFT_Choncc_Props/Skins/Skin3/Materials/ArtToys_Red_Mat"
                    Submesh: string = "ArtToys_Body"
                    texture: file = 0x3e2aa79fc292a36f
                }
            }
            submeshRenderOrder: string = "Home Face_A Face_B Face_C Face_D"
            overrideBoundingBox: option[vec3] = { 2000, 200, 2000 }
            EmitterSubmeshAvatarToHide: string = "Eyes Mouth"
            initialSubmeshShadowsToHide: string = "Phiz_A Baby Scissors Phiz_B Needles_A Baguette_A CakeA Omelerice Smears Needles_B Needles_D Needles_C Ribbon"
            rigPoseModifierData: list[pointer] = {
                ConformToPathRigPoseModifierData {
                    mStartingJointName: hash = "tail1"
                    mEndingJointName: hash = "tail4"
                    mDefaultMaskName: hash = 0x7136e1bc
                    mMaxBoneAngle: f32 = 45
                    mDampingValue: f32 = 30
                    mVelMultiplier: f32 = -0.25
                }
            }
            fresnelColor: rgba = { 17, 150, 2, 255 }
            ReducedBoneSkinning: bool = true
            InitialSubmeshAvatarToHide: string = "Eye_A Eye_B Screen_B"
            materialController: pointer = 0xeaf8e31e {}
            brushAlphaOverride: f32 = 0.6
        }
        iconSquare: option[file] = 0x33230a4aafe5ac1d
        mResourceResolver: link = "Characters/TFTDebug_ShadowArmy_Tank5/Skins/Skin0/Resources"
        mAdditionalResourceResolvers: list[link] = { "Maps/Shipping/Map22/MapSkins/Default/Resources" }
        championSkinName: string = "TFT_Set15Carousel_Props"
        armorMaterial: string = "Metal"
        emoteBuffbone: string = ""
        godrayFXbone: string = ""
    }
    "Characters/TFTDebug_ShadowArmy_Carry1/Skins/Skin0" = TftSkinCharacterDataProperties {
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = { "SightWardSkin140", "TFT_GoldMine", "TFT_GoldMineSkin02" }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "SightWard_Skin140"
                    bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                    Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                    voiceOver: bool = true
                }
            }
        }
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/TFT_GoldMine/Animations/Skin13"
        }
        healthBarData: embed = CharacterHealthBarDataRecord {
            hpPerTick: f32 = 1
            unitHealthBarStyle: u8 = 15
            showWhileUntargetable: bool = true
            AlphaOutWhileUntargetable: bool = false
        }
        objectPath: hash = "Characters/TFTDebug_ShadowArmy_Carry2/Skins/Root"
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skl"
            simpleSkin: string = "ASSETS/Characters/TFT_GoldMine/Skins/Skin13/TFT_GoldMine_LunarCity.skn"
            texture: file = 0x43537bd0f3b684e6
            SkinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            castShadows: bool = false
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            Material: link = "Characters/TFT4_LunarRevel_Boat/Skins/Skin0/Materials/Diffuse_Alpha_inst"
            boundingCylinderRadius: f32 = 300
            boundingCylinderHeight: f32 = 300
            initialSubmeshToHide: string = "Hologram_Temp_A_MAT"
            materialOverride: list[embed] = {
                SkinMeshDataProperties_MaterialOverride {
                    Material: link = "Characters/TFT_Choncc_Props/Skins/Skin3/Materials/ArtToys_Red_Mat"
                    Submesh: string = "ArtToys_Body"
                    texture: file = 0x3e2aa79fc292a36f
                }
            }
            submeshRenderOrder: string = "Home Face_A Face_B Face_C Face_D"
            overrideBoundingBox: option[vec3] = { 2000, 200, 2000 }
            EmitterSubmeshAvatarToHide: string = "Eyes Mouth"
            initialSubmeshShadowsToHide: string = "Phiz_A Baby Scissors Phiz_B Needles_A Baguette_A CakeA Omelerice Smears Needles_B Needles_D Needles_C Ribbon"
            rigPoseModifierData: list[pointer] = {
                ConformToPathRigPoseModifierData {
                    mStartingJointName: hash = "tail1"
                    mEndingJointName: hash = "tail4"
                    mDefaultMaskName: hash = 0x7136e1bc
                    mMaxBoneAngle: f32 = 45
                    mDampingValue: f32 = 30
                    mVelMultiplier: f32 = -0.25
                }
            }
            fresnelColor: rgba = { 17, 150, 2, 255 }
            ReducedBoneSkinning: bool = true
            InitialSubmeshAvatarToHide: string = "Eye_A Eye_B Screen_B"
            materialController: pointer = 0xeaf8e31e {}
            brushAlphaOverride: f32 = 0.6
        }
        iconSquare: option[file] = 0x33230a4aafe5ac1d
        mResourceResolver: link = "Characters/TFTDebug_ShadowArmy_Tank5/Skins/Skin0/Resources"
        mAdditionalResourceResolvers: list[link] = { "Maps/Shipping/Map22/MapSkins/Default/Resources" }
        championSkinName: string = "TFT_Set15Carousel_Props"
        armorMaterial: string = "Metal"
        emoteBuffbone: string = ""
        godrayFXbone: string = ""
    }
    0x0024ec3c = TftItemData {
        mName: string = "TFT17_Augment_EkkoGodAugment"
        constants: embed = TftConstants {
            0xdf085b93: map[hash,pointer] = {
                "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                "HealthPerTacHealth" = GameModeConstantFloat {
                    mValue: f32 = 2.5
                }
                "Health" = 0x8beb0550 {
                    DefaultValue: f32 = 12
                    0xb9562e5b: map[u32,f32] = {
                        3 = 6
                        3 = 1
                        3 = 1
                    }
                }
                "Shield" = 0x6a0aa453 {
                    values: list2[f32] = { 500, 600, 700 }
                }
            }
        }
        ItemTags: list2[hash] = { 0x719abef1, 0xce1fd21c, 0xb72bd3bf }
        IsAugment: bool = true
        mDisplayNameTra: string = "TFT17_MarketOffering_Name_EkkoGodAugment"
        mDescriptionNameTra: string = "TFT17_MarketOffering_Desc_EkkoGodAugment"
        mArmoryIconOverridePath: file = 0xffa1d77c9e7c83b8
        mIconPath: file = 0x51c47e7603ac2986
        0x41b0f90b: hash = "ClientStates/Gameplay/UX/TFT/UiMaterials/Augments/Set17/ChoiceUI/GodAugmentEkko_II"
        IconMaterial: hash = "ClientStates/Gameplay/UX/TFT/UiMaterials/Augments/Set17/Hexcore/GodAugmentEkko_II"
        mColor: option[rgba] = { 76, 241, 255, 255 }
        MutuallyExclusiveItems: list[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless1", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless2", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless3" }
        AssociatedTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_AnimaSquad", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_ManaTrait", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Timebreaker" }
        0x609ed8a4: list2[string] = { "TFT17_Augment_AnimaSquad_Commander", "TFT17_LeonaCarry", "TFT17_Mordekaiser" }
        VfxResourceResolver: link = 0x5b9faefe
        UnitPropertyOverrides: list2[embed] = {
            0x5184e3a5 {
                UnitProperty: link = 0x9900870a
                0x5f22a7f6: string = "TFT14_Hacked_ChainVest_Name"
                0x2afda2ce: string = "TFT14_UnstableItem_Desc"
            }
        }
        mCodexDisplayIndex: i32 = 7
        mRandomAnimationStrengthRange: vec2 = { 0.2, 2 }
        AssociatedCharacterName: string = "TFT8_Vayne"
        mAlternativeCompositions: list[embed] = {
            TftItemComposition {}
        }
        mComposition: list[link] = { 0x75b4d8ea, 0x2fbebfd0, 0x1c7c6920 }
        mIsUnique: bool = true
        IncompatibleTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_DarkinWeapon", 0xc06a6626, 0x39642af4 }
        value: map[u8,i32] = {
            0 = 0
            0 = -5
            4 = 450
        }
        BonusTrait: link = 0xc06a6626
        ShopData: link = 0x885d96a2
        BonusTraits: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Fountain", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Huntress" }
    }
    0x06ac27dd = TftItemData {
        mName: string = "TFT17_Augment_EkkoGodAugment"
        constants: embed = TftConstants {
            0xdf085b93: map[hash,pointer] = {
                "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                "HealthPerTacHealth" = GameModeConstantFloat {
                    mValue: f32 = 2.5
                }
                "Health" = 0x8beb0550 {
                    DefaultValue: f32 = 12
                    0xb9562e5b: map[u32,f32] = {
                        3 = 6
                        3 = 1
                        3 = 1
                    }
                }
                "Shield" = 0x6a0aa453 {
                    values: list2[f32] = { 500, 600, 700 }
                }
            }
        }
        ItemTags: list2[hash] = { 0x719abef1, 0xce1fd21c, 0xb72bd3bf }
        IsAugment: bool = true
        mDisplayNameTra: string = "TFT17_MarketOffering_Name_EkkoGodAugment"
        mDescriptionNameTra: string = "TFT17_MarketOffering_Desc_EkkoGodAugment"
        mArmoryIconOverridePath: file = 0xffa1d77c9e7c83b8
        mIconPath: file = 0x51c47e7603ac2986
        0x41b0f90b: hash = "ClientStates/Gameplay/UX/TFT/UiMaterials/Augments/Set17/ChoiceUI/GodAugmentEkko_II"
        IconMaterial: hash = "ClientStates/Gameplay/UX/TFT/UiMaterials/Augments/Set17/Hexcore/GodAugmentEkko_II"
        mColor: option[rgba] = { 76, 241, 255, 255 }
        MutuallyExclusiveItems: list[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless1", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless2", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless3" }
        AssociatedTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_AnimaSquad", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_ManaTrait", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Timebreaker" }
        0x609ed8a4: list2[string] = { "TFT17_Augment_AnimaSquad_Commander", "TFT17_LeonaCarry", "TFT17_Mordekaiser" }
        VfxResourceResolver: link = 0x5b9faefe
        UnitPropertyOverrides: list2[embed] = {
            0x5184e3a5 {
                UnitProperty: link = 0x9900870a
                0x5f22a7f6: string = "TFT14_Hacked_ChainVest_Name"
                0x2afda2ce: string = "TFT14_UnstableItem_Desc"
            }
        }
        mCodexDisplayIndex: i32 = 7
        mRandomAnimationStrengthRange: vec2 = { 0.2, 2 }
        AssociatedCharacterName: string = "TFT8_Vayne"
        mAlternativeCompositions: list[embed] = {
            TftItemComposition {}
        }
        mComposition: list[link] = { 0x75b4d8ea, 0x2fbebfd0, 0x1c7c6920 }
        mIsUnique: bool = true
        IncompatibleTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_DarkinWeapon", 0xc06a6626, 0x39642af4 }
        value: map[u8,i32] = {
            0 = 0
            0 = -5
            4 = 450
        }
        BonusTrait: link = 0xc06a6626
        ShopData: link = 0x885d96a2
        BonusTraits: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Fountain", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Huntress" }
    }
    0x06f844a8 = TftItemData {
        mName: string = "TFT17_Augment_EkkoGodAugment"
        constants: embed = TftConstants {
            0xdf085b93: map[hash,pointer] = {
                "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                "HealthPerTacHealth" = GameModeConstantFloat {
                    mValue: f32 = 2.5
                }
                "Health" = 0x8beb0550 {
                    DefaultValue: f32 = 12
                    0xb9562e5b: map[u32,f32] = {
                        3 = 6
                        3 = 1
                        3 = 1
                    }
                }
                "Shield" = 0x6a0aa453 {
                    values: list2[f32] = { 500, 600, 700 }
                }
            }
        }
        ItemTags: list2[hash] = { 0x719abef1, 0xce1fd21c, 0xb72bd3bf }
        IsAugment: bool = true
        mDisplayNameTra: string = "TFT17_MarketOffering_Name_EkkoGodAugment"
        mDescriptionNameTra: string = "TFT17_MarketOffering_Desc_EkkoGodAugment"
        mArmoryIconOverridePath: file = 0xffa1d77c9e7c83b8
        mIconPath: file = 0x51c47e7603ac2986
        0x41b0f90b: hash = "ClientStates/Gameplay/UX/TFT/UiMaterials/Augments/Set17/ChoiceUI/GodAugmentEkko_II"
        IconMaterial: hash = "ClientStates/Gameplay/UX/TFT/UiMaterials/Augments/Set17/Hexcore/GodAugmentEkko_II"
        mColor: option[rgba] = { 76, 241, 255, 255 }
        MutuallyExclusiveItems: list[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless1", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless2", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Traitless3" }
        AssociatedTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_AnimaSquad", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_ManaTrait", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Timebreaker" }
        0x609ed8a4: list2[string] = { "TFT17_Augment_AnimaSquad_Commander", "TFT17_LeonaCarry", "TFT17_Mordekaiser" }
        VfxResourceResolver: link = 0x5b9faefe
        UnitPropertyOverrides: list2[embed] = {
            0x5184e3a5 {
                UnitProperty: link = 0x9900870a
                0x5f22a7f6: string = "TFT14_Hacked_ChainVest_Name"
                0x2afda2ce: string = "TFT14_UnstableItem_Desc"
            }
        }
        mCodexDisplayIndex: i32 = 7
        mRandomAnimationStrengthRange: vec2 = { 0.2, 2 }
        AssociatedCharacterName: string = "TFT8_Vayne"
        mAlternativeCompositions: list[embed] = {
            TftItemComposition {}
        }
        mComposition: list[link] = { 0x75b4d8ea, 0x2fbebfd0, 0x1c7c6920 }
        mIsUnique: bool = true
        IncompatibleTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_DarkinWeapon", 0xc06a6626, 0x39642af4 }
        value: map[u8,i32] = {
            0 = 0
            0 = -5
            4 = 450
        }
        BonusTrait: link = 0xc06a6626
        ShopData: link = 0x885d96a2
        BonusTraits: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Fountain", "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Huntress" }
    }
    0xf60d8013 = 0x6a215e04 {
        ChampionName: string = "TFT17_God_Ahri"
        NameTra: string = "DisplayName_TFT17_God_Ahri"
        TitleTra: string = "Title_TFT17_God_Ahri"
        IconPath: file = 0xe5bce369f058855a
        SplashPath: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Neutral_Splash.tex"
        0x7cf93087: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Happy_Splash.tex"
        0xf7126579: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Sad_Splash.tex"
        MobileSplashPath: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Neutral_Splash_Mobile.tex"
        0x582d31f5: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Happy_Splash_Mobile.tex"
        0x7b846fc3: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Sad_Splash_Mobile.tex"
        0xbcea3f68: string = "Ahri"
        0xdd233d2f: string = "ASSETS/UX/TFT/ChampionSplashes/God_Icon/God_AhriIcon.tex"
        WEIGHT: f32 = 1
        category: string = "Gold"
        Benefits: list2[link] = { 0xee4fc7a4, 0xef4fc937, 0x29dbfa5d }
        0x66bcd454: u8 = 1
        0xca451de5: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_NineLives", 0x06f844a8, "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_TinyTitans" }
    }
    0x5c4fa441 = 0x6a215e04 {
        ChampionName: string = "TFT17_God_Ahri"
        NameTra: string = "DisplayName_TFT17_God_Ahri"
        TitleTra: string = "Title_TFT17_God_Ahri"
        IconPath: file = 0xe5bce369f058855a
        SplashPath: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Neutral_Splash.tex"
        0x7cf93087: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Happy_Splash.tex"
        0xf7126579: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Sad_Splash.tex"
        MobileSplashPath: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Neutral_Splash_Mobile.tex"
        0x582d31f5: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Happy_Splash_Mobile.tex"
        0x7b846fc3: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Sad_Splash_Mobile.tex"
        0xbcea3f68: string = "Ahri"
        0xdd233d2f: string = "ASSETS/UX/TFT/ChampionSplashes/God_Icon/God_AhriIcon.tex"
        WEIGHT: f32 = 1
        category: string = "Gold"
        Benefits: list2[link] = { 0xee4fc7a4, 0xef4fc937, 0x29dbfa5d }
        0x66bcd454: u8 = 1
        0xca451de5: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_NineLives", 0x06f844a8, "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_TinyTitans" }
    }
    0x502ed3a0 = 0x6a215e04 {
        ChampionName: string = "TFT17_God_Ahri"
        NameTra: string = "DisplayName_TFT17_God_Ahri"
        TitleTra: string = "Title_TFT17_God_Ahri"
        IconPath: file = 0xe5bce369f058855a
        SplashPath: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Neutral_Splash.tex"
        0x7cf93087: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Happy_Splash.tex"
        0xf7126579: string = "ASSETS/UX/TFT/ChampionSplashes/God_Splash/TFT17_God_Ahri_Sad_Splash.tex"
        MobileSplashPath: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Neutral_Splash_Mobile.tex"
        0x582d31f5: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Happy_Splash_Mobile.tex"
        0x7b846fc3: string = "ASSETS/UX/TFTMobile/ChampionSplashes/God_Splash/TFT17_God_Ahri_Sad_Splash_Mobile.tex"
        0xbcea3f68: string = "Ahri"
        0xdd233d2f: string = "ASSETS/UX/TFT/ChampionSplashes/God_Icon/God_AhriIcon.tex"
        WEIGHT: f32 = 1
        category: string = "Gold"
        Benefits: list2[link] = { 0xee4fc7a4, 0xef4fc937, 0x29dbfa5d }
        0x66bcd454: u8 = 1
        0xca451de5: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_NineLives", 0x06f844a8, "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_TinyTitans" }
    }
    0x006125ab = 0x19ff61ac {
        name: string = "TFT17_Benefit_XP_Small"
        GoldValue: i32 = 10
        category: u8 = 2
        NameTra: string = "TFT17_MarketOffering_XP_Desc"
        LongDescriptionTra: string = "TFT17_MarketOffering_LongDesc_XP"
        0x2dae73a9: hash = "TFT_Fear"
        0x24e84a36: bool = true
        constants: embed = TftConstants {
            0xdf085b93: map[hash,pointer] = {
                "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                "HealthPerTacHealth" = GameModeConstantFloat {
                    mValue: f32 = 2.5
                }
                "Health" = 0x8beb0550 {
                    DefaultValue: f32 = 12
                    0xb9562e5b: map[u32,f32] = {
                        3 = 6
                        3 = 1
                        3 = 1
                    }
                }
                "Shield" = 0x6a0aa453 {
                    values: list2[f32] = { 500, 600, 700 }
                }
            }
        }
        0xe123a9db: link = 0xc72c9dc1
        0x4dfeefaf: list[bool] = { false, true }
        0xcf5a2bea: i32 = 8
        IconPath: file = 0xa21d838684ed480a
        0xf5e72861: list2[link] = { 0x47844dcf, 0x4313e23b, 0x28062c9f }
        0x0bd3d33a: bool = true
        WEIGHT: f32 = 7
        ShortDescriptionTra: string = "TFT17_MarketOffering_ShortDesc_FireHex"
        0x572ee24e: list2[link] = { 0x3257f1f7, 0x937b65e8, 0x18cd84c8 }
    }
    0x28062c9f = 0x19ff61ac {
        name: string = "TFT17_Benefit_XP_Small"
        GoldValue: i32 = 10
        category: u8 = 2
        NameTra: string = "TFT17_MarketOffering_XP_Desc"
        LongDescriptionTra: string = "TFT17_MarketOffering_LongDesc_XP"
        0x2dae73a9: hash = "TFT_Fear"
        0x24e84a36: bool = true
        constants: embed = TftConstants {
            0xdf085b93: map[hash,pointer] = {
                "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                "HealthPerTacHealth" = GameModeConstantFloat {
                    mValue: f32 = 2.5
                }
                "Health" = 0x8beb0550 {
                    DefaultValue: f32 = 12
                    0xb9562e5b: map[u32,f32] = {
                        3 = 6
                        3 = 1
                        3 = 1
                    }
                }
                "Shield" = 0x6a0aa453 {
                    values: list2[f32] = { 500, 600, 700 }
                }
            }
        }
        0xe123a9db: link = 0xc72c9dc1
        0x4dfeefaf: list[bool] = { false, true }
        0xcf5a2bea: i32 = 8
        IconPath: file = 0xa21d838684ed480a
        0xf5e72861: list2[link] = { 0x47844dcf, 0x4313e23b, 0x28062c9f }
        0x0bd3d33a: bool = true
        WEIGHT: f32 = 7
        ShortDescriptionTra: string = "TFT17_MarketOffering_ShortDesc_FireHex"
        0x572ee24e: list2[link] = { 0x3257f1f7, 0x937b65e8, 0x18cd84c8 }
    }
    0x29dbfa5d = 0x19ff61ac {
        name: string = "TFT17_Benefit_XP_Small"
        GoldValue: i32 = 10
        category: u8 = 2
        NameTra: string = "TFT17_MarketOffering_XP_Desc"
        LongDescriptionTra: string = "TFT17_MarketOffering_LongDesc_XP"
        0x2dae73a9: hash = "TFT_Fear"
        0x24e84a36: bool = true
        constants: embed = TftConstants {
            0xdf085b93: map[hash,pointer] = {
                "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                "HealthPerTacHealth" = GameModeConstantFloat {
                    mValue: f32 = 2.5
                }
                "Health" = 0x8beb0550 {
                    DefaultValue: f32 = 12
                    0xb9562e5b: map[u32,f32] = {
                        3 = 6
                        3 = 1
                        3 = 1
                    }
                }
                "Shield" = 0x6a0aa453 {
                    values: list2[f32] = { 500, 600, 700 }
                }
            }
        }
        0xe123a9db: link = 0xc72c9dc1
        0x4dfeefaf: list[bool] = { false, true }
        0xcf5a2bea: i32 = 8
        IconPath: file = 0xa21d838684ed480a
        0xf5e72861: list2[link] = { 0x47844dcf, 0x4313e23b, 0x28062c9f }
        0x0bd3d33a: bool = true
        WEIGHT: f32 = 7
        ShortDescriptionTra: string = "TFT17_MarketOffering_ShortDesc_FireHex"
        0x572ee24e: list2[link] = { 0x3257f1f7, 0x937b65e8, 0x18cd84c8 }
    }
    "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_AnimaSquad" = TftTraitData {
        mName: string = "TFT17_AnimaSquad"
        mDisplayNameTra: string = "tft_trait_displayname_TFT17_AnimaSquad"
        mDescriptionNameTra: string = "tft_trait_description_TFT17_AnimaSquad"
        mIconPath: file = 0xbc898ec18f2b092b
        TraitType: u8 = 1
        InnateTraitSets: list[embed] = {
            TftBaseTraitSetData {
                constants: embed = TftConstants {
                    0xdf085b93: map[hash,pointer] = {
                        "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                            mValue: i32 = 2
                        }
                        "HealthPerTacHealth" = GameModeConstantFloat {
                            mValue: f32 = 2.5
                        }
                        "Health" = 0x8beb0550 {
                            DefaultValue: f32 = 12
                            0xb9562e5b: map[u32,f32] = {
                                3 = 6
                                3 = 1
                                3 = 1
                            }
                        }
                        "Shield" = 0x6a0aa453 {
                            values: list2[f32] = { 500, 600, 700 }
                        }
                    }
                }
                0x86b5abcb: list2[embed] = {
                    0x76621fa6 {
                        targetStrategy: u8 = 3
                        buffName: string = "TFT17_AnimaSquad_PlayerBuff"
                        TeamToBuff: u8 = 1
                    }
                }
                activatedBuffName: string = "TFT16_TraitVFXDefender"
            }
        }
        mConditionalTraitSets: list[embed] = {
            TftConditionalTraitSetData {
                0x86b5abcb: list2[embed] = {
                    0x76621fa6 {
                        targetStrategy: u8 = 3
                        buffName: string = "TFT17_AnimaSquad_PlayerBuff"
                        TeamToBuff: u8 = 1
                    }
                }
                activatedBuffName: string = "TFT17_TraitVFXAnimaSquad"
                MinUnits: u32 = 3
                MaxUnits: option[u32] = 4
                Style: u8 = 5
                constants: embed = TftConstants {
                    0xdf085b93: map[hash,pointer] = {
                        "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                            mValue: i32 = 2
                        }
                        "HealthPerTacHealth" = GameModeConstantFloat {
                            mValue: f32 = 2.5
                        }
                        "Health" = 0x8beb0550 {
                            DefaultValue: f32 = 12
                            0xb9562e5b: map[u32,f32] = {
                                3 = 6
                                3 = 1
                                3 = 1
                            }
                        }
                        "Shield" = 0x6a0aa453 {
                            values: list2[f32] = { 500, 600, 700 }
                        }
                    }
                }
                RequiredUnitProperty: embed = TftRequiredUnitProperty {
                    Property: hash = 0x6a43fab9
                    ActiveCondition: bool = true
                    0x10fedaa0: bool = true
                }
                ShouldAlwaysDisplay: bool = false
                0x22d8f6bc: string = "<tftActiveRank>0x %i:3StarEnabled%</tftActiveRank> %i:tftRightArrow% <tftInactiveRank>1x %i:3StarDisabled%</tftActiveRank>"
                0x420ca0b2: bool = true
            }
        }
        TraitProgressionDisplay: u8 = 2
        0x0247448b: string = "tft_trait_description_short_TFT18_DravenBountyHunter"
        0x14b4616a: bool = true
        ShowTraitContribution: bool = false
        FootnoteTra: string = "tft_trait_footnote_Set17_CarouselMarket_EmpoweredHexTrait"
        IconDisplayStyle: u32 = 1
    }
    "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_ManaTrait" = TftTraitData {
        mName: string = "TFT17_AnimaSquad"
        mDisplayNameTra: string = "tft_trait_displayname_TFT17_AnimaSquad"
        mDescriptionNameTra: string = "tft_trait_description_TFT17_AnimaSquad"
        mIconPath: file = 0xbc898ec18f2b092b
        TraitType: u8 = 1
        InnateTraitSets: list[embed] = {
            TftBaseTraitSetData {
                constants: embed = TftConstants {
                    0xdf085b93: map[hash,pointer] = {
                        "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                            mValue: i32 = 2
                        }
                        "HealthPerTacHealth" = GameModeConstantFloat {
                            mValue: f32 = 2.5
                        }
                        "Health" = 0x8beb0550 {
                            DefaultValue: f32 = 12
                            0xb9562e5b: map[u32,f32] = {
                                3 = 6
                                3 = 1
                                3 = 1
                            }
                        }
                        "Shield" = 0x6a0aa453 {
                            values: list2[f32] = { 500, 600, 700 }
                        }
                    }
                }
                0x86b5abcb: list2[embed] = {
                    0x76621fa6 {
                        targetStrategy: u8 = 3
                        buffName: string = "TFT17_AnimaSquad_PlayerBuff"
                        TeamToBuff: u8 = 1
                    }
                }
                activatedBuffName: string = "TFT16_TraitVFXDefender"
            }
        }
        mConditionalTraitSets: list[embed] = {
            TftConditionalTraitSetData {
                0x86b5abcb: list2[embed] = {
                    0x76621fa6 {
                        targetStrategy: u8 = 3
                        buffName: string = "TFT17_AnimaSquad_PlayerBuff"
                        TeamToBuff: u8 = 1
                    }
                }
                activatedBuffName: string = "TFT17_TraitVFXAnimaSquad"
                MinUnits: u32 = 3
                MaxUnits: option[u32] = 4
                Style: u8 = 5
                constants: embed = TftConstants {
                    0xdf085b93: map[hash,pointer] = {
                        "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                            mValue: i32 = 2
                        }
                        "HealthPerTacHealth" = GameModeConstantFloat {
                            mValue: f32 = 2.5
                        }
                        "Health" = 0x8beb0550 {
                            DefaultValue: f32 = 12
                            0xb9562e5b: map[u32,f32] = {
                                3 = 6
                                3 = 1
                                3 = 1
                            }
                        }
                        "Shield" = 0x6a0aa453 {
                            values: list2[f32] = { 500, 600, 700 }
                        }
                    }
                }
                RequiredUnitProperty: embed = TftRequiredUnitProperty {
                    Property: hash = 0x6a43fab9
                    ActiveCondition: bool = true
                    0x10fedaa0: bool = true
                }
                ShouldAlwaysDisplay: bool = false
                0x22d8f6bc: string = "<tftActiveRank>0x %i:3StarEnabled%</tftActiveRank> %i:tftRightArrow% <tftInactiveRank>1x %i:3StarDisabled%</tftActiveRank>"
                0x420ca0b2: bool = true
            }
        }
        TraitProgressionDisplay: u8 = 2
        0x0247448b: string = "tft_trait_description_short_TFT18_DravenBountyHunter"
        0x14b4616a: bool = true
        ShowTraitContribution: bool = false
        FootnoteTra: string = "tft_trait_footnote_Set17_CarouselMarket_EmpoweredHexTrait"
        IconDisplayStyle: u32 = 1
    }
    "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_FlexTrait" = TftTraitData {
        mName: string = "TFT17_AnimaSquad"
        mDisplayNameTra: string = "tft_trait_displayname_TFT17_AnimaSquad"
        mDescriptionNameTra: string = "tft_trait_description_TFT17_AnimaSquad"
        mIconPath: file = 0xbc898ec18f2b092b
        TraitType: u8 = 1
        InnateTraitSets: list[embed] = {
            TftBaseTraitSetData {
                constants: embed = TftConstants {
                    0xdf085b93: map[hash,pointer] = {
                        "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                            mValue: i32 = 2
                        }
                        "HealthPerTacHealth" = GameModeConstantFloat {
                            mValue: f32 = 2.5
                        }
                        "Health" = 0x8beb0550 {
                            DefaultValue: f32 = 12
                            0xb9562e5b: map[u32,f32] = {
                                3 = 6
                                3 = 1
                                3 = 1
                            }
                        }
                        "Shield" = 0x6a0aa453 {
                            values: list2[f32] = { 500, 600, 700 }
                        }
                    }
                }
                0x86b5abcb: list2[embed] = {
                    0x76621fa6 {
                        targetStrategy: u8 = 3
                        buffName: string = "TFT17_AnimaSquad_PlayerBuff"
                        TeamToBuff: u8 = 1
                    }
                }
                activatedBuffName: string = "TFT16_TraitVFXDefender"
            }
        }
        mConditionalTraitSets: list[embed] = {
            TftConditionalTraitSetData {
                0x86b5abcb: list2[embed] = {
                    0x76621fa6 {
                        targetStrategy: u8 = 3
                        buffName: string = "TFT17_AnimaSquad_PlayerBuff"
                        TeamToBuff: u8 = 1
                    }
                }
                activatedBuffName: string = "TFT17_TraitVFXAnimaSquad"
                MinUnits: u32 = 3
                MaxUnits: option[u32] = 4
                Style: u8 = 5
                constants: embed = TftConstants {
                    0xdf085b93: map[hash,pointer] = {
                        "NumRemovers_TOOLTIPONLY" = GameModeConstantInteger {
                            mValue: i32 = 2
                        }
                        "HealthPerTacHealth" = GameModeConstantFloat {
                            mValue: f32 = 2.5
                        }
                        "Health" = 0x8beb0550 {
                            DefaultValue: f32 = 12
                            0xb9562e5b: map[u32,f32] = {
                                3 = 6
                                3 = 1
                                3 = 1
                            }
                        }
                        "Shield" = 0x6a0aa453 {
                            values: list2[f32] = { 500, 600, 700 }
                        }
                    }
                }
                RequiredUnitProperty: embed = TftRequiredUnitProperty {
                    Property: hash = 0x6a43fab9
                    ActiveCondition: bool = true
                    0x10fedaa0: bool = true
                }
                ShouldAlwaysDisplay: bool = false
                0x22d8f6bc: string = "<tftActiveRank>0x %i:3StarEnabled%</tftActiveRank> %i:tftRightArrow% <tftInactiveRank>1x %i:3StarDisabled%</tftActiveRank>"
                0x420ca0b2: bool = true
            }
        }
        TraitProgressionDisplay: u8 = 2
        0x0247448b: string = "tft_trait_description_short_TFT18_DravenBountyHunter"
        0x14b4616a: bool = true
        ShowTraitContribution: bool = false
        FootnoteTra: string = "tft_trait_footnote_Set17_CarouselMarket_EmpoweredHexTrait"
        IconDisplayStyle: u32 = 1
    }
    0x9900870a = TftUnitPropertyDefinition {
        # DefaultValue: pointer variants seen: TftUnitPropertyValueBool, TftUnitPropertyValueFloat, TftUnitPropertyValueInteger, TftUnitPropertyValueString, TftUnitPropertyValueIntegerSet
        DefaultValue: pointer = TftUnitPropertyValueBool {
            value: bool = true
        }
        ReplicationRule: u32 = 1
        CombinationRule: u32 = 7
        name: string = "TFT14_UnstableComponent"
        lifetime: u32 = 1
        IsCloneable: bool = false
    }
    0x1381d0a8 = TftUnitPropertyDefinition {
        # DefaultValue: pointer variants seen: TftUnitPropertyValueBool, TftUnitPropertyValueFloat, TftUnitPropertyValueInteger, TftUnitPropertyValueString, TftUnitPropertyValueIntegerSet
        DefaultValue: pointer = TftUnitPropertyValueBool {
            value: bool = true
        }
        ReplicationRule: u32 = 1
        CombinationRule: u32 = 7
        name: string = "TFT14_UnstableComponent"
        lifetime: u32 = 1
        IsCloneable: bool = false
    }
    0x78cda17d = TftUnitPropertyDefinition {
        # DefaultValue: pointer variants seen: TftUnitPropertyValueBool, TftUnitPropertyValueFloat, TftUnitPropertyValueInteger, TftUnitPropertyValueString, TftUnitPropertyValueIntegerSet
        DefaultValue: pointer = TftUnitPropertyValueBool {
            value: bool = true
        }
        ReplicationRule: u32 = 1
        CombinationRule: u32 = 7
        name: string = "TFT14_UnstableComponent"
        lifetime: u32 = 1
        IsCloneable: bool = false
    }
    0x11046135 = 0xf9cfefd4 {
        PathHash: hash = 0x11046135
        0x16d7ad2b: bool = true
        0xb7c0bbbc: link = 0x502ed3a0
    }
    0x1d20719b = 0xf9cfefd4 {
        PathHash: hash = 0x11046135
        0x16d7ad2b: bool = true
        0xb7c0bbbc: link = 0x502ed3a0
    }
    0x21d3ff4e = 0xf9cfefd4 {
        PathHash: hash = 0x11046135
        0x16d7ad2b: bool = true
        0xb7c0bbbc: link = 0x502ed3a0
    }
    "WadFiles/TFTSet16" = WadFileDescriptor {}
    "WadFiles/TFTSetEvent5YR" = WadFileDescriptor {}
    "WadFiles/TFTSet10" = WadFileDescriptor {}
    "Characters/TFT16_XinZhao" = TftCharacter {
        FilepathHash: file = 0x49d555160b7ccf61
        name: string = "TFT16_XinZhao"
    }
    "Characters/TFT16_Ambessa" = TftCharacter {
        FilepathHash: file = 0x49d555160b7ccf61
        name: string = "TFT16_XinZhao"
    }
    "Characters/TFT13_MissMage" = TftCharacter {
        FilepathHash: file = 0x49d555160b7ccf61
        name: string = "TFT16_XinZhao"
    }
    "Maps/Shipping/Map22" = Map {
        mapStringId: string = "TFT"
        characterLists: list2[link] = { 0x48b7e1ca, 0x625658d8, 0x8039cff4 }
        SharedCharacterLists: list2[link] = { 0xe340b68e }
        AdditionalCharacterLists: list2[link] = { 0x2c7e1b6f }
        WadDependencies: list2[string] = { "WadFiles/TFTCommon", "WadFiles/Companions" }
        mapSkins: list2[link] = { "Maps/Shipping/Map22/MapSkins/Default", "Maps/Shipping/Map22/MapSkins/MemoryBudget", "Maps/Shipping/Map22/MapSkins/Tutorial" }
        InitialVisibilityMask: u8 = 67
        VisibilityFlagDefines: embed = MapVisibilityFlagDefinitions {
            FlagDefinitions: list[embed] = {
                MapVisibilityFlagDefinition {
                    name: hash = "Stage1"
                    BitIndex: u8 = 2
                    TransitionTime: f32 = 0.8
                }
            }
            FlagRange: embed = MapVisibilityFlagRange {
                maxIndex: u8 = 5
            }
        }
        FogOfWarProperties: link = 0x2e12b5cb
    }
    0x417fd0fc = ScriptDataObject {
        mName: string = "TFT13_Augment_Ambusher_Stage3LootValue"
        mConstants: map[string,pointer] = {
            "1" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "TFT6_Merc_X_Chest" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "Common" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
            "ArmoryTable_TFT14_Suits_Heist15" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "TFT14_Immortal_DamageAmp1" = GameModeConstantVector3f {
                mValue: vec3 = { 0, 0.08, 0 }
            }
            "GoopTitle" = GameModeConstantTRAKey {
                mValue: string = "TFT14_Encounter_LuckyShops_Description"
            }
            "InvalidAugments" = 0x80996016 {
                items: list2[link] = { 0x3c6eee90, "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_NoScoutNoPivot", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SoloLeveling" }
            }
            "TraitActive" = 0x43e9418e {
                Trait: link = 0x39642af4
            }
            "IsTrait" = GameModeConstantBool {
                mValue: bool = true
            }
            "Primary" = 0x71ae72e5 {
                traits: list2[link] = { 0xa0ccf038, 0x915a6902, 0x965ec772 }
            }
            "ThreeStarSpecificUnit" = 0x9f9ec6c2 {
                Characters: list2[hash] = { "Characters/TFT15_Lulu/CharacterRecords/Root", "Characters/TFT15_KogMaw/CharacterRecords/Root", "Characters/TFT15_Smolder/CharacterRecords/Root" }
            }
            "1" = 0xa82b69c9 {
                Item: link = 0xb21ecb03
            }
        }
        mRequiredConstantsGroup: link = 0xb874104c
    }
    0x64b439bf = ScriptDataObject {
        mName: string = "TFT13_Augment_Ambusher_Stage3LootValue"
        mConstants: map[string,pointer] = {
            "1" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "TFT6_Merc_X_Chest" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "Common" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
            "ArmoryTable_TFT14_Suits_Heist15" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "TFT14_Immortal_DamageAmp1" = GameModeConstantVector3f {
                mValue: vec3 = { 0, 0.08, 0 }
            }
            "GoopTitle" = GameModeConstantTRAKey {
                mValue: string = "TFT14_Encounter_LuckyShops_Description"
            }
            "InvalidAugments" = 0x80996016 {
                items: list2[link] = { 0x3c6eee90, "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_NoScoutNoPivot", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SoloLeveling" }
            }
            "TraitActive" = 0x43e9418e {
                Trait: link = 0x39642af4
            }
            "IsTrait" = GameModeConstantBool {
                mValue: bool = true
            }
            "Primary" = 0x71ae72e5 {
                traits: list2[link] = { 0xa0ccf038, 0x915a6902, 0x965ec772 }
            }
            "ThreeStarSpecificUnit" = 0x9f9ec6c2 {
                Characters: list2[hash] = { "Characters/TFT15_Lulu/CharacterRecords/Root", "Characters/TFT15_KogMaw/CharacterRecords/Root", "Characters/TFT15_Smolder/CharacterRecords/Root" }
            }
            "1" = 0xa82b69c9 {
                Item: link = 0xb21ecb03
            }
        }
        mRequiredConstantsGroup: link = 0xb874104c
    }
    0x78ac0791 = ScriptDataObject {
        mName: string = "TFT13_Augment_Ambusher_Stage3LootValue"
        mConstants: map[string,pointer] = {
            "1" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "TFT6_Merc_X_Chest" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "Common" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
            "ArmoryTable_TFT14_Suits_Heist15" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "TFT14_Immortal_DamageAmp1" = GameModeConstantVector3f {
                mValue: vec3 = { 0, 0.08, 0 }
            }
            "GoopTitle" = GameModeConstantTRAKey {
                mValue: string = "TFT14_Encounter_LuckyShops_Description"
            }
            "InvalidAugments" = 0x80996016 {
                items: list2[link] = { 0x3c6eee90, "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_NoScoutNoPivot", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SoloLeveling" }
            }
            "TraitActive" = 0x43e9418e {
                Trait: link = 0x39642af4
            }
            "IsTrait" = GameModeConstantBool {
                mValue: bool = true
            }
            "Primary" = 0x71ae72e5 {
                traits: list2[link] = { 0xa0ccf038, 0x915a6902, 0x965ec772 }
            }
            "ThreeStarSpecificUnit" = 0x9f9ec6c2 {
                Characters: list2[hash] = { "Characters/TFT15_Lulu/CharacterRecords/Root", "Characters/TFT15_KogMaw/CharacterRecords/Root", "Characters/TFT15_Smolder/CharacterRecords/Root" }
            }
            "1" = 0xa82b69c9 {
                Item: link = 0xb21ecb03
            }
        }
        mRequiredConstantsGroup: link = 0xb874104c
    }
    0x0ea9a6f5 = TftTagList {
        IsItemTag: bool = true
        tags: list2[hash] = { "Health", 0x15b72700, "Heal" }
    }
    0x268918fc = TftTagList {
        IsItemTag: bool = true
        tags: list2[hash] = { "Health", 0x15b72700, "Heal" }
    }
    0x3133d573 = TftTagList {
        IsItemTag: bool = true
        tags: list2[hash] = { "Health", 0x15b72700, "Heal" }
    }
    "Maps/Shipping/Map22/Items/Set16_Void_Mutations" = TFTItemList {
        name: string = "Set16_Void_Mutations"
        mItems: list2[link] = { "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_AdrenalineModules", "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_IronCarapace", "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_LeechingNucleus" }
        VfxResourceResolver: link = 0x44c6ef9e
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/Set14_Items_Augments" = TFTItemList {
        name: string = "Set16_Void_Mutations"
        mItems: list2[link] = { "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_AdrenalineModules", "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_IronCarapace", "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_LeechingNucleus" }
        VfxResourceResolver: link = 0x44c6ef9e
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/Set14_Items" = TFTItemList {
        name: string = "Set16_Void_Mutations"
        mItems: list2[link] = { "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_AdrenalineModules", "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_IronCarapace", "Maps/Shipping/Map22/Items/Set16_Void_Mutations/TFT16_Consumable_Void_LeechingNucleus" }
        VfxResourceResolver: link = 0x44c6ef9e
    }
    "Maps/Shipping/Map22/Sets/TFTSet14" = TFTSetData {
        name: string = "TFTSet14"
        CoreName: string = "TFTSet14"
        displayName: string = "DisplayName_TFT_Set14"
        number: u32 = 14
        AugmentContainerTexture: string = "ASSETS/UX/TFTMobile/PostGame/gear.tex"
        AugmentContainerName: string = "TFT6_AugmentCard_Title"
        0x46413d37: i32 = 4
        DebugCharacterLists: list2[link] = { 0x48b7e1ca }
        characterLists: list2[link] = { 0x365eee50, 0x3aac87ae }
        tftCharacterLists: list2[link] = { 0xf4b9b202, 0x919a0c1f, 0x17f294dc }
        itemLists: list2[link] = { "Maps/Shipping/Map22/Common/Common_Items", "Maps/Shipping/Map22/Sets/TFTSet14/Set14_Items", "Maps/Shipping/Map22/Common/Common_Items_Augments" }
        TraitLists: list2[link] = { 0x0f444ef4, 0xb384ddcc, 0x9dc6f890 }
        ShopDataLists: list2[link] = { 0x22173fed, 0x65ba2997, 0xc04d65f6 }
        DropRateTables: map[string,link] = {
            "Shop" = 0x1ee21754
            "StampBag1" = 0xa9e0308a
            "StampBag2" = 0xaae0321d
        }
        ShopContentData: link = 0x37aa156a
        TeamPlannerSetData: pointer = TftTeamPlannerSetData {
            0x93fcfdc6: string = "DisplayName_TFT_Set14"
            SetHeaderName: string = "DisplayName_TFT_Set14"
            0xb8c2cc83: pointer = 0xc4587d4a {
                UnselectedDefault: string = "%i:TFTSet14UnselectedDefault%"
                UnselectedClicked: string = "%i:TFTSet14UnselectedClicked%"
                UnselectedHover: string = "%i:TFTSet14UnselectedHover%"
                UnselectedInactive: string = "%i:TFTSet14UnselectedInactive%"
                SelectedDefault: string = "%i:TFTSet14SelectedDefault%"
                SelectedClicked: string = "%i:TFTSet14SelectedClicked%"
                SelectedHover: string = "%i:TFTSet14SelectedHover%"
                SelectedInactive: string = "%i:TFTSet14SelectedInactive%"
            }
        }
        ScriptData: map[string,pointer] = {
            "TierBagListName" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "SetNumber" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "EmblemArmoryContentDefinition" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
            "TFT_ChanceOfRarePortal" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "SharedDraftExcludedChampions" = 0x9f9ec6c2 {
                Characters: list2[hash] = { "Characters/TFT15_Lulu/CharacterRecords/Root", "Characters/TFT15_KogMaw/CharacterRecords/Root", "Characters/TFT15_Smolder/CharacterRecords/Root" }
            }
            "TutorialAugmentsEnabled" = GameModeConstantBool {
                mValue: bool = true
            }
            "SixCostCarouselAllUnitsOdds" = 0x6a0aa453 {
                values: list2[f32] = { 500, 600, 700 }
            }
        }
        StageRoundData: link = 0x5c32edd2
        0xfc63519e: map[string,link] = {
            "AllCombat" = 0xfb96569f
            "AllCombat" = 0xfb96569f
            "AllCombat" = 0xfb96569f
        }
        RegionPortalList: link = 0xd5ed8db2
        EncounterList: link = 0xb07cabdc
        0x032ade10: map[string,link] = {
            "CyberneticItems_Tank" = 0x27918c9d
            "CyberneticItems_Carry" = 0x82c5fd6c
            "CyberneticItems_All" = 0x7ba69400
        }
        VfxResourceResolver: link = "Maps/Shipping/Map22/Sets/TFTSet14/Resources"
        AudioFeature: link = 0xb83410ae
        ItemTagData: map[hash,embed] = {
            0x24d36c27 = TftItemTagData {
                TRAKey: string = "TFT_Augment_Economic_Category"
            }
        }
        BinFileContainers: list2[hash] = { "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific", "Maps/Shipping/Map22/Sets/TFTSet13/SetSpecific", "Maps/Shipping/Map22/Sets/TFTSet3/SetSpecific" }
        0x47f76f2b: map[i32,link] = {
            1 = 0x86490d89
            1 = 0x86490d89
            1 = 0x54c05060
        }
        CarouselMapSkin: link = "Maps/Shipping/Map22/MapSkins/CarouselSet14"
        RsbotData: link = 0x07e59d3e
        BotSkillData: map[u8,link] = {
            0 = 0xd9301837
            6 = 0x712b4718
            7 = 0x722b48ab
        }
        0x876a220d: link = 0x03bfadba
        0x37ed6c58: map[string,link] = {
            "TFT_PAIRS" = "Maps/Shipping/Map22/Sets/TFTSet14_PAIRS"
            "TFT_PVE_PUZZLE" = "Maps/Shipping/Map22/Sets/TFTSet14_PVEMODE"
            "TFTTURBO" = "Maps/Shipping/Map22/Sets/TFTSet14_TURBO"
        }
        0x08dad7b8: flag = true
        AdditionalBankUnits: link = 0x4fcd500c
        # InfoNubData: pointer variants seen: TftTraitInfoNubData
        InfoNubData: pointer = 0x7d09e1d2 {
            0xeb74e3c6: hash = "ClientStates/Gameplay/UX/TFT/TFTUnitShop/UIBase/TFT_UnitShop/MainShopView/TFT_Chosen_DropRates"
            ActiveTitleKey: string = "tft10_infonub_title_headliner_active"
            ActiveBodyKey: string = "tft10_infonub_body_headliner_active"
            InactiveTitleKey: string = "tft10_infonub_title_headliner_inactive"
            InactiveBodyKey: string = "tft10_infonub_body_headliner_inactive"
            UnitProperty: link = 0xb3cef663
        }
        AugmentUiOverride: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        UnitShopUiOverride: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x1d43802b: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x8d56bbf6: list2[link] = { 0x8e9834dc, 0x91983995, 0x90983802 }
        0xe6c62bd9: link = 0xe6ddca72
        0xf99705af: list2[link] = { 0x973dd4db, 0xc19efb79, "Maps/Shipping/Map22/Sets/TFTSet16_PVEMODE/Resources" }
        0x8876469a: string = "TFT13_OpeningEncounter_Title"
        GameStartSequenceOverride: hash = 0x227121e3
        0x0f5c7941: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x9370f055: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x40d2e7e6: link = 0xe0ae66c4
        0x1743f77c: hash = "TFT_Top4_Background_Temp"
        0xa8dec1d4: f32 = 4.25
        0x0a8ae70b: list2[link] = { 0xda2c0933, 0x7ead2b77 }
        MarketData: link = 0xefcc3b10
        0x9b590e1d: link = 0x7bb02036
        0x11090d80: link = 0xf1f5b025
        0xdacd2fc1: pointer = 0x252c22fd {
            0x07e29603: u8 = 3
            0xa211c44d: bool = false
        }
        0xa91dafb1: map[u8,embed] = {
            4 = 0xb5f666f3 {
                UnitProperty: link = 0xb52e4ad6
                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Bilgewater"
            }
        }
        0x912b57cb: flag = true
        TftGameType: u32 = 4
        0x34e20808: list2[u8] = { 20 }
        PveData: link = 0xdb57a371
        0x22cc712f: link = 0x58545497
        0x0d042916: flag = true
        0x416ab5f5: flag = true
        CompanionHealthPerTickMark: u32 = 2
        0x8e557b7b: list2[link] = { 0x236dd499 }
        CustomShopTooltip: link = 0x7c328810
        0x4bf0e5a9: link = 0xa4a68c4b
        0xc58ff569: link = 0x3379bbe7
    }
    "Maps/Shipping/Map22/Sets/TFTSet18" = TFTSetData {
        name: string = "TFTSet14"
        CoreName: string = "TFTSet14"
        displayName: string = "DisplayName_TFT_Set14"
        number: u32 = 14
        AugmentContainerTexture: string = "ASSETS/UX/TFTMobile/PostGame/gear.tex"
        AugmentContainerName: string = "TFT6_AugmentCard_Title"
        0x46413d37: i32 = 4
        DebugCharacterLists: list2[link] = { 0x48b7e1ca }
        characterLists: list2[link] = { 0x365eee50, 0x3aac87ae }
        tftCharacterLists: list2[link] = { 0xf4b9b202, 0x919a0c1f, 0x17f294dc }
        itemLists: list2[link] = { "Maps/Shipping/Map22/Common/Common_Items", "Maps/Shipping/Map22/Sets/TFTSet14/Set14_Items", "Maps/Shipping/Map22/Common/Common_Items_Augments" }
        TraitLists: list2[link] = { 0x0f444ef4, 0xb384ddcc, 0x9dc6f890 }
        ShopDataLists: list2[link] = { 0x22173fed, 0x65ba2997, 0xc04d65f6 }
        DropRateTables: map[string,link] = {
            "Shop" = 0x1ee21754
            "StampBag1" = 0xa9e0308a
            "StampBag2" = 0xaae0321d
        }
        ShopContentData: link = 0x37aa156a
        TeamPlannerSetData: pointer = TftTeamPlannerSetData {
            0x93fcfdc6: string = "DisplayName_TFT_Set14"
            SetHeaderName: string = "DisplayName_TFT_Set14"
            0xb8c2cc83: pointer = 0xc4587d4a {
                UnselectedDefault: string = "%i:TFTSet14UnselectedDefault%"
                UnselectedClicked: string = "%i:TFTSet14UnselectedClicked%"
                UnselectedHover: string = "%i:TFTSet14UnselectedHover%"
                UnselectedInactive: string = "%i:TFTSet14UnselectedInactive%"
                SelectedDefault: string = "%i:TFTSet14SelectedDefault%"
                SelectedClicked: string = "%i:TFTSet14SelectedClicked%"
                SelectedHover: string = "%i:TFTSet14SelectedHover%"
                SelectedInactive: string = "%i:TFTSet14SelectedInactive%"
            }
        }
        ScriptData: map[string,pointer] = {
            "TierBagListName" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "SetNumber" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "EmblemArmoryContentDefinition" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
            "TFT_ChanceOfRarePortal" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "SharedDraftExcludedChampions" = 0x9f9ec6c2 {
                Characters: list2[hash] = { "Characters/TFT15_Lulu/CharacterRecords/Root", "Characters/TFT15_KogMaw/CharacterRecords/Root", "Characters/TFT15_Smolder/CharacterRecords/Root" }
            }
            "TutorialAugmentsEnabled" = GameModeConstantBool {
                mValue: bool = true
            }
            "SixCostCarouselAllUnitsOdds" = 0x6a0aa453 {
                values: list2[f32] = { 500, 600, 700 }
            }
        }
        StageRoundData: link = 0x5c32edd2
        0xfc63519e: map[string,link] = {
            "AllCombat" = 0xfb96569f
            "AllCombat" = 0xfb96569f
            "AllCombat" = 0xfb96569f
        }
        RegionPortalList: link = 0xd5ed8db2
        EncounterList: link = 0xb07cabdc
        0x032ade10: map[string,link] = {
            "CyberneticItems_Tank" = 0x27918c9d
            "CyberneticItems_Carry" = 0x82c5fd6c
            "CyberneticItems_All" = 0x7ba69400
        }
        VfxResourceResolver: link = "Maps/Shipping/Map22/Sets/TFTSet14/Resources"
        AudioFeature: link = 0xb83410ae
        ItemTagData: map[hash,embed] = {
            0x24d36c27 = TftItemTagData {
                TRAKey: string = "TFT_Augment_Economic_Category"
            }
        }
        BinFileContainers: list2[hash] = { "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific", "Maps/Shipping/Map22/Sets/TFTSet13/SetSpecific", "Maps/Shipping/Map22/Sets/TFTSet3/SetSpecific" }
        0x47f76f2b: map[i32,link] = {
            1 = 0x86490d89
            1 = 0x86490d89
            1 = 0x54c05060
        }
        CarouselMapSkin: link = "Maps/Shipping/Map22/MapSkins/CarouselSet14"
        RsbotData: link = 0x07e59d3e
        BotSkillData: map[u8,link] = {
            0 = 0xd9301837
            6 = 0x712b4718
            7 = 0x722b48ab
        }
        0x876a220d: link = 0x03bfadba
        0x37ed6c58: map[string,link] = {
            "TFT_PAIRS" = "Maps/Shipping/Map22/Sets/TFTSet14_PAIRS"
            "TFT_PVE_PUZZLE" = "Maps/Shipping/Map22/Sets/TFTSet14_PVEMODE"
            "TFTTURBO" = "Maps/Shipping/Map22/Sets/TFTSet14_TURBO"
        }
        0x08dad7b8: flag = true
        AdditionalBankUnits: link = 0x4fcd500c
        # InfoNubData: pointer variants seen: TftTraitInfoNubData
        InfoNubData: pointer = 0x7d09e1d2 {
            0xeb74e3c6: hash = "ClientStates/Gameplay/UX/TFT/TFTUnitShop/UIBase/TFT_UnitShop/MainShopView/TFT_Chosen_DropRates"
            ActiveTitleKey: string = "tft10_infonub_title_headliner_active"
            ActiveBodyKey: string = "tft10_infonub_body_headliner_active"
            InactiveTitleKey: string = "tft10_infonub_title_headliner_inactive"
            InactiveBodyKey: string = "tft10_infonub_body_headliner_inactive"
            UnitProperty: link = 0xb3cef663
        }
        AugmentUiOverride: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        UnitShopUiOverride: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x1d43802b: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x8d56bbf6: list2[link] = { 0x8e9834dc, 0x91983995, 0x90983802 }
        0xe6c62bd9: link = 0xe6ddca72
        0xf99705af: list2[link] = { 0x973dd4db, 0xc19efb79, "Maps/Shipping/Map22/Sets/TFTSet16_PVEMODE/Resources" }
        0x8876469a: string = "TFT13_OpeningEncounter_Title"
        GameStartSequenceOverride: hash = 0x227121e3
        0x0f5c7941: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x9370f055: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x40d2e7e6: link = 0xe0ae66c4
        0x1743f77c: hash = "TFT_Top4_Background_Temp"
        0xa8dec1d4: f32 = 4.25
        0x0a8ae70b: list2[link] = { 0xda2c0933, 0x7ead2b77 }
        MarketData: link = 0xefcc3b10
        0x9b590e1d: link = 0x7bb02036
        0x11090d80: link = 0xf1f5b025
        0xdacd2fc1: pointer = 0x252c22fd {
            0x07e29603: u8 = 3
            0xa211c44d: bool = false
        }
        0xa91dafb1: map[u8,embed] = {
            4 = 0xb5f666f3 {
                UnitProperty: link = 0xb52e4ad6
                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Bilgewater"
            }
        }
        0x912b57cb: flag = true
        TftGameType: u32 = 4
        0x34e20808: list2[u8] = { 20 }
        PveData: link = 0xdb57a371
        0x22cc712f: link = 0x58545497
        0x0d042916: flag = true
        0x416ab5f5: flag = true
        CompanionHealthPerTickMark: u32 = 2
        0x8e557b7b: list2[link] = { 0x236dd499 }
        CustomShopTooltip: link = 0x7c328810
        0x4bf0e5a9: link = 0xa4a68c4b
        0xc58ff569: link = 0x3379bbe7
    }
    "Maps/Shipping/Map22/Sets/TFTSet13" = TFTSetData {
        name: string = "TFTSet14"
        CoreName: string = "TFTSet14"
        displayName: string = "DisplayName_TFT_Set14"
        number: u32 = 14
        AugmentContainerTexture: string = "ASSETS/UX/TFTMobile/PostGame/gear.tex"
        AugmentContainerName: string = "TFT6_AugmentCard_Title"
        0x46413d37: i32 = 4
        DebugCharacterLists: list2[link] = { 0x48b7e1ca }
        characterLists: list2[link] = { 0x365eee50, 0x3aac87ae }
        tftCharacterLists: list2[link] = { 0xf4b9b202, 0x919a0c1f, 0x17f294dc }
        itemLists: list2[link] = { "Maps/Shipping/Map22/Common/Common_Items", "Maps/Shipping/Map22/Sets/TFTSet14/Set14_Items", "Maps/Shipping/Map22/Common/Common_Items_Augments" }
        TraitLists: list2[link] = { 0x0f444ef4, 0xb384ddcc, 0x9dc6f890 }
        ShopDataLists: list2[link] = { 0x22173fed, 0x65ba2997, 0xc04d65f6 }
        DropRateTables: map[string,link] = {
            "Shop" = 0x1ee21754
            "StampBag1" = 0xa9e0308a
            "StampBag2" = 0xaae0321d
        }
        ShopContentData: link = 0x37aa156a
        TeamPlannerSetData: pointer = TftTeamPlannerSetData {
            0x93fcfdc6: string = "DisplayName_TFT_Set14"
            SetHeaderName: string = "DisplayName_TFT_Set14"
            0xb8c2cc83: pointer = 0xc4587d4a {
                UnselectedDefault: string = "%i:TFTSet14UnselectedDefault%"
                UnselectedClicked: string = "%i:TFTSet14UnselectedClicked%"
                UnselectedHover: string = "%i:TFTSet14UnselectedHover%"
                UnselectedInactive: string = "%i:TFTSet14UnselectedInactive%"
                SelectedDefault: string = "%i:TFTSet14SelectedDefault%"
                SelectedClicked: string = "%i:TFTSet14SelectedClicked%"
                SelectedHover: string = "%i:TFTSet14SelectedHover%"
                SelectedInactive: string = "%i:TFTSet14SelectedInactive%"
            }
        }
        ScriptData: map[string,pointer] = {
            "TierBagListName" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "SetNumber" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "EmblemArmoryContentDefinition" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
            "TFT_ChanceOfRarePortal" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "SharedDraftExcludedChampions" = 0x9f9ec6c2 {
                Characters: list2[hash] = { "Characters/TFT15_Lulu/CharacterRecords/Root", "Characters/TFT15_KogMaw/CharacterRecords/Root", "Characters/TFT15_Smolder/CharacterRecords/Root" }
            }
            "TutorialAugmentsEnabled" = GameModeConstantBool {
                mValue: bool = true
            }
            "SixCostCarouselAllUnitsOdds" = 0x6a0aa453 {
                values: list2[f32] = { 500, 600, 700 }
            }
        }
        StageRoundData: link = 0x5c32edd2
        0xfc63519e: map[string,link] = {
            "AllCombat" = 0xfb96569f
            "AllCombat" = 0xfb96569f
            "AllCombat" = 0xfb96569f
        }
        RegionPortalList: link = 0xd5ed8db2
        EncounterList: link = 0xb07cabdc
        0x032ade10: map[string,link] = {
            "CyberneticItems_Tank" = 0x27918c9d
            "CyberneticItems_Carry" = 0x82c5fd6c
            "CyberneticItems_All" = 0x7ba69400
        }
        VfxResourceResolver: link = "Maps/Shipping/Map22/Sets/TFTSet14/Resources"
        AudioFeature: link = 0xb83410ae
        ItemTagData: map[hash,embed] = {
            0x24d36c27 = TftItemTagData {
                TRAKey: string = "TFT_Augment_Economic_Category"
            }
        }
        BinFileContainers: list2[hash] = { "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific", "Maps/Shipping/Map22/Sets/TFTSet13/SetSpecific", "Maps/Shipping/Map22/Sets/TFTSet3/SetSpecific" }
        0x47f76f2b: map[i32,link] = {
            1 = 0x86490d89
            1 = 0x86490d89
            1 = 0x54c05060
        }
        CarouselMapSkin: link = "Maps/Shipping/Map22/MapSkins/CarouselSet14"
        RsbotData: link = 0x07e59d3e
        BotSkillData: map[u8,link] = {
            0 = 0xd9301837
            6 = 0x712b4718
            7 = 0x722b48ab
        }
        0x876a220d: link = 0x03bfadba
        0x37ed6c58: map[string,link] = {
            "TFT_PAIRS" = "Maps/Shipping/Map22/Sets/TFTSet14_PAIRS"
            "TFT_PVE_PUZZLE" = "Maps/Shipping/Map22/Sets/TFTSet14_PVEMODE"
            "TFTTURBO" = "Maps/Shipping/Map22/Sets/TFTSet14_TURBO"
        }
        0x08dad7b8: flag = true
        AdditionalBankUnits: link = 0x4fcd500c
        # InfoNubData: pointer variants seen: TftTraitInfoNubData
        InfoNubData: pointer = 0x7d09e1d2 {
            0xeb74e3c6: hash = "ClientStates/Gameplay/UX/TFT/TFTUnitShop/UIBase/TFT_UnitShop/MainShopView/TFT_Chosen_DropRates"
            ActiveTitleKey: string = "tft10_infonub_title_headliner_active"
            ActiveBodyKey: string = "tft10_infonub_body_headliner_active"
            InactiveTitleKey: string = "tft10_infonub_title_headliner_inactive"
            InactiveBodyKey: string = "tft10_infonub_body_headliner_inactive"
            UnitProperty: link = 0xb3cef663
        }
        AugmentUiOverride: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        UnitShopUiOverride: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x1d43802b: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x8d56bbf6: list2[link] = { 0x8e9834dc, 0x91983995, 0x90983802 }
        0xe6c62bd9: link = 0xe6ddca72
        0xf99705af: list2[link] = { 0x973dd4db, 0xc19efb79, "Maps/Shipping/Map22/Sets/TFTSet16_PVEMODE/Resources" }
        0x8876469a: string = "TFT13_OpeningEncounter_Title"
        GameStartSequenceOverride: hash = 0x227121e3
        0x0f5c7941: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x9370f055: pointer = TftUiPropertyOverrideLoadableGroup {
            BaseLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIBase_Augments_Set10"
            MobileLoadable: hash = "ClientStates/Gameplay/UX/TFT/TFTArmory_Augments/UIMobile_Augments_Set10"
        }
        0x40d2e7e6: link = 0xe0ae66c4
        0x1743f77c: hash = "TFT_Top4_Background_Temp"
        0xa8dec1d4: f32 = 4.25
        0x0a8ae70b: list2[link] = { 0xda2c0933, 0x7ead2b77 }
        MarketData: link = 0xefcc3b10
        0x9b590e1d: link = 0x7bb02036
        0x11090d80: link = 0xf1f5b025
        0xdacd2fc1: pointer = 0x252c22fd {
            0x07e29603: u8 = 3
            0xa211c44d: bool = false
        }
        0xa91dafb1: map[u8,embed] = {
            4 = 0xb5f666f3 {
                UnitProperty: link = 0xb52e4ad6
                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Bilgewater"
            }
        }
        0x912b57cb: flag = true
        TftGameType: u32 = 4
        0x34e20808: list2[u8] = { 20 }
        PveData: link = 0xdb57a371
        0x22cc712f: link = 0x58545497
        0x0d042916: flag = true
        0x416ab5f5: flag = true
        CompanionHealthPerTickMark: u32 = 2
        0x8e557b7b: list2[link] = { 0x236dd499 }
        CustomShopTooltip: link = 0x7c328810
        0x4bf0e5a9: link = 0xa4a68c4b
        0xc58ff569: link = 0x3379bbe7
    }
    0xb07cabdc = TftEncounterList {
        Distributions: list2[link] = { 0x6ca8dae7, 0x6ba8d954, 0x6ea8de0d }
        Encounters: list2[link] = { 0x3cd7afcf, 0xb96b3713, 0xb552e233 }
    }
    0x046f8c90 = TftEncounterList {
        Distributions: list2[link] = { 0x6ca8dae7, 0x6ba8d954, 0x6ea8de0d }
        Encounters: list2[link] = { 0x3cd7afcf, 0xb96b3713, 0xb552e233 }
    }
    0xedc2181e = TftEncounterList {
        Distributions: list2[link] = { 0x6ca8dae7, 0x6ba8d954, 0x6ea8de0d }
        Encounters: list2[link] = { 0x3cd7afcf, 0xb96b3713, 0xb552e233 }
    }
    0x00099891 = TftEncounterData {
        name: string = "TFT14_Encounter_Hack_CategoryAugment_Chaos"
        0xee030e3d: u8 = 0
        0xac397529: f32 = 0
        ScriptData: map[string,pointer] = {
            "CategoryAugment_ItemTag" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "EncounterLength" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "EncounterRulesText" = GameModeConstantTRAKey {
                mValue: string = "TFT14_Encounter_LuckyShops_Description"
            }
            "Stage" = 0x8beb0550 {
                DefaultValue: f32 = 12
                0xb9562e5b: map[u32,f32] = {
                    3 = 6
                    3 = 1
                    3 = 1
                }
            }
            "AllowedRounds" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
        EncounterTags: list2[hash] = { 0x76fb7542, 0xcc9fe568, 0x10d4aba0 }
        ExcludedEncounters: list2[link] = { 0x276de616, 0xea0457c1, 0xfc21e3df }
        0xf1f30bb9: list2[i32] = { 2, 1, 3 }
        VfxResourceResolver: hash = 0xb2906d93
        BiomeTexturePath: file = 0x19a0c14f7de6552b
        ExcludedAugments: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_TableScraps", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_PrismaticPipeline", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_ShopGlitch" }
        AllowedStages: list2[i32] = { 2, 1, 3 }
        0x6900f7b1: list2[i32] = { 1 }
    }
    0x8a277e97 = TftEncounterData {
        name: string = "TFT14_Encounter_Hack_CategoryAugment_Chaos"
        0xee030e3d: u8 = 0
        0xac397529: f32 = 0
        ScriptData: map[string,pointer] = {
            "CategoryAugment_ItemTag" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "EncounterLength" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "EncounterRulesText" = GameModeConstantTRAKey {
                mValue: string = "TFT14_Encounter_LuckyShops_Description"
            }
            "Stage" = 0x8beb0550 {
                DefaultValue: f32 = 12
                0xb9562e5b: map[u32,f32] = {
                    3 = 6
                    3 = 1
                    3 = 1
                }
            }
            "AllowedRounds" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
        EncounterTags: list2[hash] = { 0x76fb7542, 0xcc9fe568, 0x10d4aba0 }
        ExcludedEncounters: list2[link] = { 0x276de616, 0xea0457c1, 0xfc21e3df }
        0xf1f30bb9: list2[i32] = { 2, 1, 3 }
        VfxResourceResolver: hash = 0xb2906d93
        BiomeTexturePath: file = 0x19a0c14f7de6552b
        ExcludedAugments: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_TableScraps", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_PrismaticPipeline", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_ShopGlitch" }
        AllowedStages: list2[i32] = { 2, 1, 3 }
        0x6900f7b1: list2[i32] = { 1 }
    }
    0x036c3811 = TftEncounterData {
        name: string = "TFT14_Encounter_Hack_CategoryAugment_Chaos"
        0xee030e3d: u8 = 0
        0xac397529: f32 = 0
        ScriptData: map[string,pointer] = {
            "CategoryAugment_ItemTag" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "EncounterLength" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "EncounterRulesText" = GameModeConstantTRAKey {
                mValue: string = "TFT14_Encounter_LuckyShops_Description"
            }
            "Stage" = 0x8beb0550 {
                DefaultValue: f32 = 12
                0xb9562e5b: map[u32,f32] = {
                    3 = 6
                    3 = 1
                    3 = 1
                }
            }
            "AllowedRounds" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
        EncounterTags: list2[hash] = { 0x76fb7542, 0xcc9fe568, 0x10d4aba0 }
        ExcludedEncounters: list2[link] = { 0x276de616, 0xea0457c1, 0xfc21e3df }
        0xf1f30bb9: list2[i32] = { 2, 1, 3 }
        VfxResourceResolver: hash = 0xb2906d93
        BiomeTexturePath: file = 0x19a0c14f7de6552b
        ExcludedAugments: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_TableScraps", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_PrismaticPipeline", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_ShopGlitch" }
        AllowedStages: list2[i32] = { 2, 1, 3 }
        0x6900f7b1: list2[i32] = { 1 }
    }
    0x6ba8d954 = 0x42c94584 {
        name: string = "TFT14_EncounterDistribution_B"
        0x72a9c287: f32 = 10
        0xb6f73c55: list2[embed] = {
            0x2b6fac9a {
                tag: hash = 0x10d4aba0
                Amount: i32 = 1
            }
        }
        0xabe35607: list2[i32] = { 1 }
        0xcb4a2ffc: list2[i32] = { 1 }
        0xb6460367: list2[i32] = { 2, 1 }
        0x8b21d9dc: list2[i32] = { 2, 1 }
        0x78442b2f: list2[embed] = {
            0x2b6fac9a {
                tag: hash = 0x10d4aba0
                Amount: i32 = 1
            }
        }
    }
    0x6ca8dae7 = 0x42c94584 {
        name: string = "TFT14_EncounterDistribution_B"
        0x72a9c287: f32 = 10
        0xb6f73c55: list2[embed] = {
            0x2b6fac9a {
                tag: hash = 0x10d4aba0
                Amount: i32 = 1
            }
        }
        0xabe35607: list2[i32] = { 1 }
        0xcb4a2ffc: list2[i32] = { 1 }
        0xb6460367: list2[i32] = { 2, 1 }
        0x8b21d9dc: list2[i32] = { 2, 1 }
        0x78442b2f: list2[embed] = {
            0x2b6fac9a {
                tag: hash = 0x10d4aba0
                Amount: i32 = 1
            }
        }
    }
    0x6ea8de0d = 0x42c94584 {
        name: string = "TFT14_EncounterDistribution_B"
        0x72a9c287: f32 = 10
        0xb6f73c55: list2[embed] = {
            0x2b6fac9a {
                tag: hash = 0x10d4aba0
                Amount: i32 = 1
            }
        }
        0xabe35607: list2[i32] = { 1 }
        0xcb4a2ffc: list2[i32] = { 1 }
        0xb6460367: list2[i32] = { 2, 1 }
        0x8b21d9dc: list2[i32] = { 2, 1 }
        0x78442b2f: list2[embed] = {
            0x2b6fac9a {
                tag: hash = 0x10d4aba0
                Amount: i32 = 1
            }
        }
    }
    0xd5ed8db2 = TftRegionPortalList {
        RegionPortals: list2[link] = { "Maps/Shipping/Map22/Portals/TFT_Portals_Augments_TripleGold", "Maps/Shipping/Map22/Portals/TFT_Portals_Gold_GoldSubscription", "Maps/Shipping/Map22/Portals/TFT_Portals_Unique_ScuttlePuddle" }
        0x48a30fbc: list[string] = { "RegionPortal0", "RegionPortal1", "RegionPortal2" }
    }
    0xeef95d23 = TftRegionPortalList {
        RegionPortals: list2[link] = { "Maps/Shipping/Map22/Portals/TFT_Portals_Augments_TripleGold", "Maps/Shipping/Map22/Portals/TFT_Portals_Gold_GoldSubscription", "Maps/Shipping/Map22/Portals/TFT_Portals_Unique_ScuttlePuddle" }
        0x48a30fbc: list[string] = { "RegionPortal0", "RegionPortal1", "RegionPortal2" }
    }
    0xa918e650 = TftRegionPortalList {
        RegionPortals: list2[link] = { "Maps/Shipping/Map22/Portals/TFT_Portals_Augments_TripleGold", "Maps/Shipping/Map22/Portals/TFT_Portals_Gold_GoldSubscription", "Maps/Shipping/Map22/Portals/TFT_Portals_Unique_ScuttlePuddle" }
        0x48a30fbc: list[string] = { "RegionPortal0", "RegionPortal1", "RegionPortal2" }
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Varus" = TftShopData {
        mName: string = "TFT14_Varus"
        mRarity: u8 = 9
        0x4d4e5cf5: u32 = 754
        BaseCost: i32 = 3
        AbilityIconPath: file = 0x44726f80d46515bc
        PcSplashPath: file = 0x4a04c999a873acf4
        SquareSplashPath: file = 0x9080a48f5c9c07cf
        TeamPlannerSplashPath: file = 0x6071a7358f996354
        TeamPlannerPortraitPath: file = 0x1a91bedc517a0bd1
        mDisplayNameTra: string = "DisplayName_TFT14_Varus"
        mAbilityNameTra: string = "Spell_TFT14_VarusSpell_Name"
        mDescriptionTra: string = "Spell_TFT14_VarusSpell_Tooltip"
        0x3451d6e4: string = "ASSETS/Characters/TFT16_Kalista/Skins/Base/Images/TFT16_Kalista_ChampUnlock.tex"
        SellOverwriteTra: string = "Spell_TFT16_ShippingRouteMinionSpell_Tooltip"
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Jarvan" = TftShopData {
        mName: string = "TFT14_Varus"
        mRarity: u8 = 9
        0x4d4e5cf5: u32 = 754
        BaseCost: i32 = 3
        AbilityIconPath: file = 0x44726f80d46515bc
        PcSplashPath: file = 0x4a04c999a873acf4
        SquareSplashPath: file = 0x9080a48f5c9c07cf
        TeamPlannerSplashPath: file = 0x6071a7358f996354
        TeamPlannerPortraitPath: file = 0x1a91bedc517a0bd1
        mDisplayNameTra: string = "DisplayName_TFT14_Varus"
        mAbilityNameTra: string = "Spell_TFT14_VarusSpell_Name"
        mDescriptionTra: string = "Spell_TFT14_VarusSpell_Tooltip"
        0x3451d6e4: string = "ASSETS/Characters/TFT16_Kalista/Skins/Base/Images/TFT16_Kalista_ChampUnlock.tex"
        SellOverwriteTra: string = "Spell_TFT16_ShippingRouteMinionSpell_Tooltip"
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_DrMundo" = TftShopData {
        mName: string = "TFT14_Varus"
        mRarity: u8 = 9
        0x4d4e5cf5: u32 = 754
        BaseCost: i32 = 3
        AbilityIconPath: file = 0x44726f80d46515bc
        PcSplashPath: file = 0x4a04c999a873acf4
        SquareSplashPath: file = 0x9080a48f5c9c07cf
        TeamPlannerSplashPath: file = 0x6071a7358f996354
        TeamPlannerPortraitPath: file = 0x1a91bedc517a0bd1
        mDisplayNameTra: string = "DisplayName_TFT14_Varus"
        mAbilityNameTra: string = "Spell_TFT14_VarusSpell_Name"
        mDescriptionTra: string = "Spell_TFT14_VarusSpell_Tooltip"
        0x3451d6e4: string = "ASSETS/Characters/TFT16_Kalista/Skins/Base/Images/TFT16_Kalista_ChampUnlock.tex"
        SellOverwriteTra: string = "Spell_TFT16_ShippingRouteMinionSpell_Tooltip"
    }
    0x03bfadba = 0x5a7d5141 {
        Boards: list2[embed] = {
            0xfbd2dcc6 {
                name: string = "TFT14_StreetDemon_1"
                Positions: list2[embed] = {
                    TftBoardPosition {
                        Col: i32 = 3
                        Row: i32 = 3
                    }
                }
            }
        }
    }
    0x291865a6 = 0x5a7d5141 {
        Boards: list2[embed] = {
            0xfbd2dcc6 {
                name: string = "TFT14_StreetDemon_1"
                Positions: list2[embed] = {
                    TftBoardPosition {
                        Col: i32 = 3
                        Row: i32 = 3
                    }
                }
            }
        }
    }
    0x07e59d3e = TftRsbotData {
        0x77721473: list2[embed] = {
            0xdec5122e {
                comp: embed = 0xc90736f4 {
                    name: string = "Set14_AnimaSquad"
                    Rows: list2[embed] = {
                        0xfacd8b68 {
                            BoardPosition: embed = TftBoardPosition {
                                Col: i32 = 3
                                Row: i32 = 3
                            }
                            ChampionNames: list2[string] = { "TFT14_Seraphine", "TFT14_Zyra", "TFT14_Shaco" }
                        }
                    }
                }
            }
        }
        0x0f6e276c: embed = 0x20b66cd9 {
            Planning: embed = 0x12b69e95 {
                behaviors: list2[embed] = {
                    0xfe897399 {
                        name: string = "TFT_Bot_Behavior_ArmoryBase"
                        RunOnce: bool = false
                    }
                }
            }
            0x6eb7250f: list2[embed] = {
                0x50714aa1 {
                    Item: link = "Maps/Shipping/Map22/Items/TFT14/TFT14_Mob_Consumable_BossSelector"
                    Trait: link = "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Mob"
                    0x733c40f0: list2[string] = { "TFT14_MissFortune", "TFT14_TwistedFate", "TFT14_Braum" }
                }
            }
        }
        0xb0a8523e: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_SlowAndSteady", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Recombobulator", "Maps/Shipping/Map22/Augments/Shared/TFT7_Augment_ThinkFast" }
    }
    0x5d19139d = TftRsbotData {
        0x77721473: list2[embed] = {
            0xdec5122e {
                comp: embed = 0xc90736f4 {
                    name: string = "Set14_AnimaSquad"
                    Rows: list2[embed] = {
                        0xfacd8b68 {
                            BoardPosition: embed = TftBoardPosition {
                                Col: i32 = 3
                                Row: i32 = 3
                            }
                            ChampionNames: list2[string] = { "TFT14_Seraphine", "TFT14_Zyra", "TFT14_Shaco" }
                        }
                    }
                }
            }
        }
        0x0f6e276c: embed = 0x20b66cd9 {
            Planning: embed = 0x12b69e95 {
                behaviors: list2[embed] = {
                    0xfe897399 {
                        name: string = "TFT_Bot_Behavior_ArmoryBase"
                        RunOnce: bool = false
                    }
                }
            }
            0x6eb7250f: list2[embed] = {
                0x50714aa1 {
                    Item: link = "Maps/Shipping/Map22/Items/TFT14/TFT14_Mob_Consumable_BossSelector"
                    Trait: link = "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Mob"
                    0x733c40f0: list2[string] = { "TFT14_MissFortune", "TFT14_TwistedFate", "TFT14_Braum" }
                }
            }
        }
        0xb0a8523e: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_SlowAndSteady", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Recombobulator", "Maps/Shipping/Map22/Augments/Shared/TFT7_Augment_ThinkFast" }
    }
    0xbc2c953b = TftRsbotData {
        0x77721473: list2[embed] = {
            0xdec5122e {
                comp: embed = 0xc90736f4 {
                    name: string = "Set14_AnimaSquad"
                    Rows: list2[embed] = {
                        0xfacd8b68 {
                            BoardPosition: embed = TftBoardPosition {
                                Col: i32 = 3
                                Row: i32 = 3
                            }
                            ChampionNames: list2[string] = { "TFT14_Seraphine", "TFT14_Zyra", "TFT14_Shaco" }
                        }
                    }
                }
            }
        }
        0x0f6e276c: embed = 0x20b66cd9 {
            Planning: embed = 0x12b69e95 {
                behaviors: list2[embed] = {
                    0xfe897399 {
                        name: string = "TFT_Bot_Behavior_ArmoryBase"
                        RunOnce: bool = false
                    }
                }
            }
            0x6eb7250f: list2[embed] = {
                0x50714aa1 {
                    Item: link = "Maps/Shipping/Map22/Items/TFT14/TFT14_Mob_Consumable_BossSelector"
                    Trait: link = "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Mob"
                    0x733c40f0: list2[string] = { "TFT14_MissFortune", "TFT14_TwistedFate", "TFT14_Braum" }
                }
            }
        }
        0xb0a8523e: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_SlowAndSteady", "Maps/Shipping/Map22/Augments/Shared/TFT6_Augment_Recombobulator", "Maps/Shipping/Map22/Augments/Shared/TFT7_Augment_ThinkFast" }
    }
    0x712b4718 = TftBotSkillData {
        SkillAxes: map[u8,embed] = {
            0 = 0x6de4753e {
                SkillLevels: list2[embed] = {
                    0xffcac16f {
                        BehaviorsData: map[string,embed] = {
                            "TFT_Bot_Behavior_BuyXP" = 0x709bc2e4 {
                                0x0a9db704: list2[embed] = {
                                    0x87ef793c {
                                        MinPlayerLevel: i32 = 3
                                        MinRound: u32 = 1
                                        MinStage: u32 = 2
                                        0x2699a1ad: map[string,pointer] = {
                                            "BuyXPGoldThreshold" = GameModeConstantInteger {
                                                mValue: i32 = 2
                                            }
                                            "BuyXPRandomChance" = GameModeConstantFloat {
                                                mValue: f32 = 2.5
                                            }
                                            "BuyXPLevelUpOnly" = GameModeConstantBool {
                                                mValue: bool = true
                                            }
                                            "UnitPropertyWeights" = GameModeConstantStringVector {
                                                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    0x722b48ab = TftBotSkillData {
        SkillAxes: map[u8,embed] = {
            0 = 0x6de4753e {
                SkillLevels: list2[embed] = {
                    0xffcac16f {
                        BehaviorsData: map[string,embed] = {
                            "TFT_Bot_Behavior_BuyXP" = 0x709bc2e4 {
                                0x0a9db704: list2[embed] = {
                                    0x87ef793c {
                                        MinPlayerLevel: i32 = 3
                                        MinRound: u32 = 1
                                        MinStage: u32 = 2
                                        0x2699a1ad: map[string,pointer] = {
                                            "BuyXPGoldThreshold" = GameModeConstantInteger {
                                                mValue: i32 = 2
                                            }
                                            "BuyXPRandomChance" = GameModeConstantFloat {
                                                mValue: f32 = 2.5
                                            }
                                            "BuyXPLevelUpOnly" = GameModeConstantBool {
                                                mValue: bool = true
                                            }
                                            "UnitPropertyWeights" = GameModeConstantStringVector {
                                                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    0x732b4a3e = TftBotSkillData {
        SkillAxes: map[u8,embed] = {
            0 = 0x6de4753e {
                SkillLevels: list2[embed] = {
                    0xffcac16f {
                        BehaviorsData: map[string,embed] = {
                            "TFT_Bot_Behavior_BuyXP" = 0x709bc2e4 {
                                0x0a9db704: list2[embed] = {
                                    0x87ef793c {
                                        MinPlayerLevel: i32 = 3
                                        MinRound: u32 = 1
                                        MinStage: u32 = 2
                                        0x2699a1ad: map[string,pointer] = {
                                            "BuyXPGoldThreshold" = GameModeConstantInteger {
                                                mValue: i32 = 2
                                            }
                                            "BuyXPRandomChance" = GameModeConstantFloat {
                                                mValue: f32 = 2.5
                                            }
                                            "BuyXPLevelUpOnly" = GameModeConstantBool {
                                                mValue: bool = true
                                            }
                                            "UnitPropertyWeights" = GameModeConstantStringVector {
                                                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    }
                }
            }
        }
    }
    0x0f444ef4 = TftTraitList {
        mTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Immortal", "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Cutter", "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Strong" }
        VfxResourceResolver: hash = "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific/Resources"
    }
    0xb384ddcc = TftTraitList {
        mTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Immortal", "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Cutter", "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Strong" }
        VfxResourceResolver: hash = "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific/Resources"
    }
    0x9dc6f890 = TftTraitList {
        mTraits: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Immortal", "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Cutter", "Maps/Shipping/Map22/Sets/TFTSet14/Traits/TFT14_Strong" }
        VfxResourceResolver: hash = "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific/Resources"
    }
    0x27918c9d = 0xdb7bbf5f {
        0x9a7587b2: list2[embed] = {
            0x5ba2fb13 {
                data: link = 0x9caec8bb
            }
        }
    }
    0x7ba69400 = 0xdb7bbf5f {
        0x9a7587b2: list2[embed] = {
            0x5ba2fb13 {
                data: link = 0x9caec8bb
            }
        }
    }
    0x82c5fd6c = 0xdb7bbf5f {
        0x9a7587b2: list2[embed] = {
            0x5ba2fb13 {
                data: link = 0x9caec8bb
            }
        }
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/SetSpecific" = BinFileContainer {
        FilepathHash: file = 0x66e05ae7ceba0978
    }
    "Maps/Shipping/Map22/Sets/TFTSet13/SetSpecific" = BinFileContainer {
        FilepathHash: file = 0x66e05ae7ceba0978
    }
    "Maps/Shipping/Map22/Sets/TFTSet3/SetSpecific" = BinFileContainer {
        FilepathHash: file = 0x66e05ae7ceba0978
    }
    0x37aa156a = TftShopContentData {
        TierBags: list2[embed] = {
            0x5f5925f1 {
                TierBagEntries: list2[embed] = {
                    TftTierEntry {
                        ShopData: link = "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Zyra"
                        COUNT: i32 = 30
                    }
                }
            }
        }
    }
    0x9ce996ca = TftShopContentData {
        TierBags: list2[embed] = {
            0x5f5925f1 {
                TierBagEntries: list2[embed] = {
                    TftTierEntry {
                        ShopData: link = "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Zyra"
                        COUNT: i32 = 30
                    }
                }
            }
        }
    }
    0xa78eeffe = TftShopContentData {
        TierBags: list2[embed] = {
            0x5f5925f1 {
                TierBagEntries: list2[embed] = {
                    TftTierEntry {
                        ShopData: link = "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Zyra"
                        COUNT: i32 = 30
                    }
                }
            }
        }
    }
    0x5c32edd2 = TftStageRoundData {
        stages: list2[embed] = {
            TFTStageData {
                mRounds: list[link] = { "Maps/Shipping/Map22/Rounds/TFT11_Round_Encounter_Carousel_Intro", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro1", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro2" }
            }
        }
    }
    0xffcae0de = TftStageRoundData {
        stages: list2[embed] = {
            TFTStageData {
                mRounds: list[link] = { "Maps/Shipping/Map22/Rounds/TFT11_Round_Encounter_Carousel_Intro", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro1", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro2" }
            }
        }
    }
    0x9d523286 = TftStageRoundData {
        stages: list2[embed] = {
            TFTStageData {
                mRounds: list[link] = { "Maps/Shipping/Map22/Rounds/TFT11_Round_Encounter_Carousel_Intro", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro1", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro2" }
            }
        }
    }
    0x65ba2997 = TftShopDataList {
        ShopDatas: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Virus_Bloblet", "Maps/Shipping/Map22/Sets/TFTSet3/Shop/TFT3_Upgrade_GP_DeathsDaughter", "Maps/Shipping/Map22/Sets/TFTSet3/Shop/TFT3_Upgrade_GP_FireAtWill" }
    }
    0xc04d65f6 = TftShopDataList {
        ShopDatas: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Virus_Bloblet", "Maps/Shipping/Map22/Sets/TFTSet3/Shop/TFT3_Upgrade_GP_DeathsDaughter", "Maps/Shipping/Map22/Sets/TFTSet3/Shop/TFT3_Upgrade_GP_FireAtWill" }
    }
    0x9f5ece9e = TftShopDataList {
        ShopDatas: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Shop/TFT14_Virus_Bloblet", "Maps/Shipping/Map22/Sets/TFTSet3/Shop/TFT3_Upgrade_GP_DeathsDaughter", "Maps/Shipping/Map22/Sets/TFTSet3/Shop/TFT3_Upgrade_GP_FireAtWill" }
    }
    "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBags" = ScriptDataObjectList {
        mName: string = "Set14_TierBags"
        mScriptDataObjects: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag1", "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag2", "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag3" }
    }
    "Maps/Shipping/Map22/Sets/TFTSet13/Tiers/Set13_TierBags" = ScriptDataObjectList {
        mName: string = "Set14_TierBags"
        mScriptDataObjects: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag1", "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag2", "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag3" }
    }
    "Maps/Shipping/Map22/Sets/TFTSet3/Bots/Set3Personalities" = ScriptDataObjectList {
        mName: string = "Set14_TierBags"
        mScriptDataObjects: list[link] = { "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag1", "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag2", "Maps/Shipping/Map22/Sets/TFTSet14/Tiers/Set14_TierBag3" }
    }
    0xe6ddca72 = 0x80ca8a75 {
        0xf52ede4b: i32 = 12
        0x9a7587b2: list2[embed] = {
            0xe59d98ad {
                GoopBuff: link = 0xbed1f92f
                0xbc58e0e5: f32 = 0
                0xdc49452a: list2[embed] = {
                    0x825a4d66 {
                        0x372ea7c1: link = "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Scrap"
                        0xcb42a855: f32 = 0
                    }
                }
            }
        }
    }
    0xd389d202 = 0x80ca8a75 {
        0xf52ede4b: i32 = 12
        0x9a7587b2: list2[embed] = {
            0xe59d98ad {
                GoopBuff: link = 0xbed1f92f
                0xbc58e0e5: f32 = 0
                0xdc49452a: list2[embed] = {
                    0x825a4d66 {
                        0x372ea7c1: link = "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Scrap"
                        0xcb42a855: f32 = 0
                    }
                }
            }
        }
    }
    0x14881755 = 0x80ca8a75 {
        0xf52ede4b: i32 = 12
        0x9a7587b2: list2[embed] = {
            0xe59d98ad {
                GoopBuff: link = 0xbed1f92f
                0xbc58e0e5: f32 = 0
                0xdc49452a: list2[embed] = {
                    0x825a4d66 {
                        0x372ea7c1: link = "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Scrap"
                        0xcb42a855: f32 = 0
                    }
                }
            }
        }
    }
    0x03bd2b09 = TftTooltipData {
        name: string = "TFT13_GoopBuff_EnergyAbsorption_Tooltip"
        TitleTra: string = "TFT13_GoopBuff_EnergyAbsorption_Title"
        SubtitleTra: string = "TFT13_GoopBuff_Category_MagicCarry"
        DescriptionTra: string = "TFT13_GoopBuff_EnergyAbsorption_Description"
    }
    0x0512cc7c = TftTooltipData {
        name: string = "TFT13_GoopBuff_EnergyAbsorption_Tooltip"
        TitleTra: string = "TFT13_GoopBuff_EnergyAbsorption_Title"
        SubtitleTra: string = "TFT13_GoopBuff_Category_MagicCarry"
        DescriptionTra: string = "TFT13_GoopBuff_EnergyAbsorption_Description"
    }
    0x0e04ccb4 = TftTooltipData {
        name: string = "TFT13_GoopBuff_EnergyAbsorption_Tooltip"
        TitleTra: string = "TFT13_GoopBuff_EnergyAbsorption_Title"
        SubtitleTra: string = "TFT13_GoopBuff_Category_MagicCarry"
        DescriptionTra: string = "TFT13_GoopBuff_EnergyAbsorption_Description"
    }
    0xcf1ee294 = TftGoopBuffData {
        name: string = "TFT13_GoopBuff_UltimateHero"
        GoopBuffTooltip: link = 0x04ce615c
        effectAmounts: list2[embed] = {
            TftEffectAmount {
                name: hash = "NumRounds"
                value: f32 = 4
                formatString: string = "0"
            }
        }
        GoopBuffTags: list2[hash] = { 0x44055224, 0x7fa976fb, "Attack" }
        ExcludedAugments: list2[hash] = { "TFT13_Augment_AnotherAnomaly", "TFT_Augment_BronzeForLifeI", "TFT_Augment_BronzeForLife2" }
        AssociatedTraits: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Crime", "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Scrap", "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Rebel" }
    }
    0x062de479 = TftGoopBuffData {
        name: string = "TFT13_GoopBuff_UltimateHero"
        GoopBuffTooltip: link = 0x04ce615c
        effectAmounts: list2[embed] = {
            TftEffectAmount {
                name: hash = "NumRounds"
                value: f32 = 4
                formatString: string = "0"
            }
        }
        GoopBuffTags: list2[hash] = { 0x44055224, 0x7fa976fb, "Attack" }
        ExcludedAugments: list2[hash] = { "TFT13_Augment_AnotherAnomaly", "TFT_Augment_BronzeForLifeI", "TFT_Augment_BronzeForLife2" }
        AssociatedTraits: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Crime", "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Scrap", "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Rebel" }
    }
    0x07f9c801 = TftGoopBuffData {
        name: string = "TFT13_GoopBuff_UltimateHero"
        GoopBuffTooltip: link = 0x04ce615c
        effectAmounts: list2[embed] = {
            TftEffectAmount {
                name: hash = "NumRounds"
                value: f32 = 4
                formatString: string = "0"
            }
        }
        GoopBuffTags: list2[hash] = { 0x44055224, 0x7fa976fb, "Attack" }
        ExcludedAugments: list2[hash] = { "TFT13_Augment_AnotherAnomaly", "TFT_Augment_BronzeForLifeI", "TFT_Augment_BronzeForLife2" }
        AssociatedTraits: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Crime", "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Scrap", "Maps/Shipping/Map22/Sets/TFTSet13/Traits/TFT13_Rebel" }
    }
    0x2b3ab57b = GameModeConstantsGroup {
        mConstants: map[hash,pointer] = {
            0xba1327fc = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "SuppressRunesMasteriesPerks" = GameModeConstantBool {
                mValue: bool = true
            }
            "LoadscreenSettingsFile" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "aiExp_bonusExpLaneLevelDeltaMin" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "OverrideStartingCameraPosition" = GameModeConstantVector3f {
                mValue: vec3 = { 0, 0.08, 0 }
            }
            "pv_PhysicalVampModifiedDamageTags" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
    }
    0xf2101323 = GameModeConstantsGroup {
        mConstants: map[hash,pointer] = {
            0xba1327fc = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "SuppressRunesMasteriesPerks" = GameModeConstantBool {
                mValue: bool = true
            }
            "LoadscreenSettingsFile" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "aiExp_bonusExpLaneLevelDeltaMin" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "OverrideStartingCameraPosition" = GameModeConstantVector3f {
                mValue: vec3 = { 0, 0.08, 0 }
            }
            "pv_PhysicalVampModifiedDamageTags" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
    }
    0x129f6193 = GameModeConstantsGroup {
        mConstants: map[hash,pointer] = {
            0xba1327fc = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "SuppressRunesMasteriesPerks" = GameModeConstantBool {
                mValue: bool = true
            }
            "LoadscreenSettingsFile" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "aiExp_bonusExpLaneLevelDeltaMin" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "OverrideStartingCameraPosition" = GameModeConstantVector3f {
                mValue: vec3 = { 0, 0.08, 0 }
            }
            "pv_PhysicalVampModifiedDamageTags" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
    }
    0x33f0eb08 = TftRegionPortalData {
        name: string = "TFT3_RegionPortals_Bonanza"
        RegionName: string = "TreasureTrove"
        RegionTra: string = "TFT3_RegionPortals_Bonanza_Name"
        ShortDescriptionTra: string = "TFT3_RegionPortals_Bonanza_Short"
        LongDescriptionTra: string = "TFT3_RegionPortals_Bonanza_Description"
        IconPath: file = 0xeba6ec997e2e89d9
        Color: rgba = { 29, 66, 89, 255 }
        0x308bb787: hash = 0xbb185625
        rarity: u8 = 4
        effectAmounts: list2[embed] = {
            TftEffectAmount {
                name: hash = "NumRounds"
                value: f32 = 4
                formatString: string = "0"
            }
        }
        type: u32 = 6
        0xa6b48e18: bool = true
        0xca451de5: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_DualPurpose", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SilverDestiny", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SilverDestinyPlus" }
        0x98f61e8c: bool = true
    }
    0x3b675f6c = TftRegionPortalData {
        name: string = "TFT3_RegionPortals_Bonanza"
        RegionName: string = "TreasureTrove"
        RegionTra: string = "TFT3_RegionPortals_Bonanza_Name"
        ShortDescriptionTra: string = "TFT3_RegionPortals_Bonanza_Short"
        LongDescriptionTra: string = "TFT3_RegionPortals_Bonanza_Description"
        IconPath: file = 0xeba6ec997e2e89d9
        Color: rgba = { 29, 66, 89, 255 }
        0x308bb787: hash = 0xbb185625
        rarity: u8 = 4
        effectAmounts: list2[embed] = {
            TftEffectAmount {
                name: hash = "NumRounds"
                value: f32 = 4
                formatString: string = "0"
            }
        }
        type: u32 = 6
        0xa6b48e18: bool = true
        0xca451de5: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_DualPurpose", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SilverDestiny", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SilverDestinyPlus" }
        0x98f61e8c: bool = true
    }
    0x6b778c0f = TftRegionPortalData {
        name: string = "TFT3_RegionPortals_Bonanza"
        RegionName: string = "TreasureTrove"
        RegionTra: string = "TFT3_RegionPortals_Bonanza_Name"
        ShortDescriptionTra: string = "TFT3_RegionPortals_Bonanza_Short"
        LongDescriptionTra: string = "TFT3_RegionPortals_Bonanza_Description"
        IconPath: file = 0xeba6ec997e2e89d9
        Color: rgba = { 29, 66, 89, 255 }
        0x308bb787: hash = 0xbb185625
        rarity: u8 = 4
        effectAmounts: list2[embed] = {
            TftEffectAmount {
                name: hash = "NumRounds"
                value: f32 = 4
                formatString: string = "0"
            }
        }
        type: u32 = 6
        0xa6b48e18: bool = true
        0xca451de5: list2[link] = { "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_DualPurpose", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SilverDestiny", "Maps/Shipping/Map22/Augments/Shared/TFT_Augment_SilverDestinyPlus" }
        0x98f61e8c: bool = true
    }
    0x35be267d = TFTGameVariationData {
        mName: string = "TFT3_GameVariation_FourCostFirstCarousel"
        mStageIconPath: string = "ASSETS/UX/TFT/StageIcons/Galaxy_Small_LilacNebula.tex"
        mTooltipDescriptionTra: string = "TFT3_GameVariation_FourCostFirstCarousel_Desc"
        mTooltipTitleTra: string = "TFT3_GameVariation_FourCostFirstCarousel_Title"
        mAnnouncementData: link = 0x237efd8f
    }
    0x714e1867 = TFTGameVariationData {
        mName: string = "TFT3_GameVariation_FourCostFirstCarousel"
        mStageIconPath: string = "ASSETS/UX/TFT/StageIcons/Galaxy_Small_LilacNebula.tex"
        mTooltipDescriptionTra: string = "TFT3_GameVariation_FourCostFirstCarousel_Desc"
        mTooltipTitleTra: string = "TFT3_GameVariation_FourCostFirstCarousel_Title"
        mAnnouncementData: link = 0x237efd8f
    }
    0x8193c382 = TFTGameVariationData {
        mName: string = "TFT3_GameVariation_FourCostFirstCarousel"
        mStageIconPath: string = "ASSETS/UX/TFT/StageIcons/Galaxy_Small_LilacNebula.tex"
        mTooltipDescriptionTra: string = "TFT3_GameVariation_FourCostFirstCarousel_Desc"
        mTooltipTitleTra: string = "TFT3_GameVariation_FourCostFirstCarousel_Title"
        mAnnouncementData: link = 0x237efd8f
    }
    0xefcc3b10 = TftMarketData {
        0x1367a6dd: list2[link] = { 0x5c4fa441, 0xea1cd04d, 0xe9bfd94b }
        0xd98213cf: list[string] = { "CarouselMarket0", "CarouselMarket1", "CarouselMarket2" }
    }
    0x80268329 = TftMarketData {
        0x1367a6dd: list2[link] = { 0x5c4fa441, 0xea1cd04d, 0xe9bfd94b }
        0xd98213cf: list[string] = { "CarouselMarket0", "CarouselMarket1", "CarouselMarket2" }
    }
    0x4c186d08 = TftMarketData {
        0x1367a6dd: list2[link] = { 0x5c4fa441, 0xea1cd04d, 0xe9bfd94b }
        0xd98213cf: list[string] = { "CarouselMarket0", "CarouselMarket1", "CarouselMarket2" }
    }
    0x12636166 = TftItemCombination {
        Item: link = 0x5cf697ae
        0xd3c84ef7: list2[embed] = {
            0xa6a9829a {
                Item: link = 0x97da7ea3
                # Constant: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                Constant: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa49d3c36: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa49d3c36: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa59d3dc9: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa59d3dc9: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa79d40ef: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa79d40ef: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
            }
        }
    }
    0x1b0a50dc = TftItemCombination {
        Item: link = 0x5cf697ae
        0xd3c84ef7: list2[embed] = {
            0xa6a9829a {
                Item: link = 0x97da7ea3
                # Constant: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                Constant: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa49d3c36: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa49d3c36: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa59d3dc9: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa59d3dc9: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa79d40ef: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa79d40ef: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
            }
        }
    }
    0x35d3c398 = TftItemCombination {
        Item: link = 0x5cf697ae
        0xd3c84ef7: list2[embed] = {
            0xa6a9829a {
                Item: link = 0x97da7ea3
                # Constant: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                Constant: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa49d3c36: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa49d3c36: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa59d3dc9: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa59d3dc9: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
                # 0xa79d40ef: pointer variants seen: GameModeConstantInteger, GameModeConstantFloat
                0xa79d40ef: pointer = GameModeConstantInteger {
                    mValue: i32 = 2
                }
            }
        }
    }
    0x7bb02036 = TftItemCombinationList {
        ItemCombinationList: list2[link] = { 0x1b0a50dc, 0x35d3c398, 0x4dc6c09b }
    }
    0x372da146 = 0x0ee4ec7c {
        name: hash = "wolf"
        0x0c516a68: list2[embed] = {
            0x1e3ddf38 {
                0xcc9ed5ef: embed = 0x5c5e2d13 {
                    Rows: list2[embed] = {
                        0xbae016ad {
                            Columns: list2[u8] = { 0, 1 }
                        }
                    }
                }
                0x82aeb8a7: u8 = 4
            }
        }
    }
    0x3f3b8b28 = 0x0ee4ec7c {
        name: hash = "wolf"
        0x0c516a68: list2[embed] = {
            0x1e3ddf38 {
                0xcc9ed5ef: embed = 0x5c5e2d13 {
                    Rows: list2[embed] = {
                        0xbae016ad {
                            Columns: list2[u8] = { 0, 1 }
                        }
                    }
                }
                0x82aeb8a7: u8 = 4
            }
        }
    }
    0x51072fbb = 0x0ee4ec7c {
        name: hash = "wolf"
        0x0c516a68: list2[embed] = {
            0x1e3ddf38 {
                0xcc9ed5ef: embed = 0x5c5e2d13 {
                    Rows: list2[embed] = {
                        0xbae016ad {
                            Columns: list2[u8] = { 0, 1 }
                        }
                    }
                }
                0x82aeb8a7: u8 = 4
            }
        }
    }
    0x8a1014c9 = 0x30b339fb {
        0x789ea797: map[hash,embed] = {
            0xb050a5fd = TftUnlockableChampionData {
                0xd219bca8: list2[pointer] = {
                    0xf9983033 {
                        0x9c2c3852: string = "TFT17_HasZedAugment"
                        RequiredValue: i32 = 1
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Ziggs"
                        DescriptionTra: string = "Condition_TFT16_Ziggs"
                        0xcfa2b9d6: pointer = 0xc9feb84a {
                            0xd39d85bd: link = 0xd616749b
                        }
                        0x9631656f: list2[i32] = { 1, 25, 100 }
                    }
                    0x29124137 {
                        traits: list2[embed] = {
                            0xd6bc5e0c {
                                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Ionia"
                            }
                        }
                        0x2bbbc039: i32 = 5
                        0x9631656f: list2[i32] = { 3, 5, 4 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Kennen"
                        DescriptionTra: string = "Condition_TFT16_Kennen"
                    }
                    0xa630a690 {
                        Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Targon"
                        0x241519e9: i32 = 4
                        0x9631656f: list2[i32] = { 2, 3, 4 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_AurelionSol"
                        DescriptionTra: string = "Condition_AurelionSol"
                    }
                    0xbb04e22d {
                        CharacterRecord: hash = "Characters/TFT16_Jinx/CharacterRecords/Root"
                        RequiredLevel: i32 = 1
                        0x9631656f: list2[i32] = { 1, 2 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Warwick_Jinx"
                        DescriptionTra: string = "Condition_TFT16_Warwick_Jinx"
                    }
                }
                0x7dd1f577: bool = false
                CharacterRecord: hash = "Characters/TFT17_Zed/CharacterRecords/Root"
                0x86c68b6d: i32 = 9
                0x02b0fc16: u8 = 0
                0x22bcc838: bool = true
            }
        }
        UnlockableIndicatorData: embed = TftUnlockableIndicatorData {
            0xc49d0560: file = 0xe0993a707973e7ac
            0xda990ca6: file = 0xe0993a707973e7ac
            0x6e84dbd7: file = 0xe0993a707973e7ac
            0xecdf7afb: file = 0xa20d93d81af5ce79
        }
        0x663e9c58: bool = true
    }
    0x58545497 = 0x30b339fb {
        0x789ea797: map[hash,embed] = {
            0xb050a5fd = TftUnlockableChampionData {
                0xd219bca8: list2[pointer] = {
                    0xf9983033 {
                        0x9c2c3852: string = "TFT17_HasZedAugment"
                        RequiredValue: i32 = 1
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Ziggs"
                        DescriptionTra: string = "Condition_TFT16_Ziggs"
                        0xcfa2b9d6: pointer = 0xc9feb84a {
                            0xd39d85bd: link = 0xd616749b
                        }
                        0x9631656f: list2[i32] = { 1, 25, 100 }
                    }
                    0x29124137 {
                        traits: list2[embed] = {
                            0xd6bc5e0c {
                                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Ionia"
                            }
                        }
                        0x2bbbc039: i32 = 5
                        0x9631656f: list2[i32] = { 3, 5, 4 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Kennen"
                        DescriptionTra: string = "Condition_TFT16_Kennen"
                    }
                    0xa630a690 {
                        Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Targon"
                        0x241519e9: i32 = 4
                        0x9631656f: list2[i32] = { 2, 3, 4 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_AurelionSol"
                        DescriptionTra: string = "Condition_AurelionSol"
                    }
                    0xbb04e22d {
                        CharacterRecord: hash = "Characters/TFT16_Jinx/CharacterRecords/Root"
                        RequiredLevel: i32 = 1
                        0x9631656f: list2[i32] = { 1, 2 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Warwick_Jinx"
                        DescriptionTra: string = "Condition_TFT16_Warwick_Jinx"
                    }
                }
                0x7dd1f577: bool = false
                CharacterRecord: hash = "Characters/TFT17_Zed/CharacterRecords/Root"
                0x86c68b6d: i32 = 9
                0x02b0fc16: u8 = 0
                0x22bcc838: bool = true
            }
        }
        UnlockableIndicatorData: embed = TftUnlockableIndicatorData {
            0xc49d0560: file = 0xe0993a707973e7ac
            0xda990ca6: file = 0xe0993a707973e7ac
            0x6e84dbd7: file = 0xe0993a707973e7ac
            0xecdf7afb: file = 0xa20d93d81af5ce79
        }
        0x663e9c58: bool = true
    }
    0x78d4af89 = 0x30b339fb {
        0x789ea797: map[hash,embed] = {
            0xb050a5fd = TftUnlockableChampionData {
                0xd219bca8: list2[pointer] = {
                    0xf9983033 {
                        0x9c2c3852: string = "TFT17_HasZedAugment"
                        RequiredValue: i32 = 1
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Ziggs"
                        DescriptionTra: string = "Condition_TFT16_Ziggs"
                        0xcfa2b9d6: pointer = 0xc9feb84a {
                            0xd39d85bd: link = 0xd616749b
                        }
                        0x9631656f: list2[i32] = { 1, 25, 100 }
                    }
                    0x29124137 {
                        traits: list2[embed] = {
                            0xd6bc5e0c {
                                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Ionia"
                            }
                        }
                        0x2bbbc039: i32 = 5
                        0x9631656f: list2[i32] = { 3, 5, 4 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Kennen"
                        DescriptionTra: string = "Condition_TFT16_Kennen"
                    }
                    0xa630a690 {
                        Trait: link = "Maps/Shipping/Map22/Sets/TFTSet16/Traits/TFT16_Targon"
                        0x241519e9: i32 = 4
                        0x9631656f: list2[i32] = { 2, 3, 4 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_AurelionSol"
                        DescriptionTra: string = "Condition_AurelionSol"
                    }
                    0xbb04e22d {
                        CharacterRecord: hash = "Characters/TFT16_Jinx/CharacterRecords/Root"
                        RequiredLevel: i32 = 1
                        0x9631656f: list2[i32] = { 1, 2 }
                        MilestoneDescriptionTra: string = "ConditionMilestone_TFT16_Warwick_Jinx"
                        DescriptionTra: string = "Condition_TFT16_Warwick_Jinx"
                    }
                }
                0x7dd1f577: bool = false
                CharacterRecord: hash = "Characters/TFT17_Zed/CharacterRecords/Root"
                0x86c68b6d: i32 = 9
                0x02b0fc16: u8 = 0
                0x22bcc838: bool = true
            }
        }
        UnlockableIndicatorData: embed = TftUnlockableIndicatorData {
            0xc49d0560: file = 0xe0993a707973e7ac
            0xda990ca6: file = 0xe0993a707973e7ac
            0x6e84dbd7: file = 0xe0993a707973e7ac
            0xecdf7afb: file = 0xa20d93d81af5ce79
        }
        0x663e9c58: bool = true
    }
    0xda2c0933 = TFTTraitAssignmentVariation {
        0xd009f732: link = "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer"
        TraitAssignments: list2[embed] = {
            TftTraitAssignment {
                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Huntress"
                CharacterList: list2[hash] = { "Characters/TFT17_Talon/CharacterRecords/Root", "Characters/TFT17_TwistedFate/CharacterRecords/Root", "Characters/TFT17_Jax/CharacterRecords/Root" }
            }
        }
    }
    0x7ead2b77 = TFTTraitAssignmentVariation {
        0xd009f732: link = "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer"
        TraitAssignments: list2[embed] = {
            TftTraitAssignment {
                Trait: link = "Maps/Shipping/Map22/Sets/TFTSet17/Traits/TFT17_Stargazer_Huntress"
                CharacterList: list2[hash] = { "Characters/TFT17_Talon/CharacterRecords/Root", "Characters/TFT17_TwistedFate/CharacterRecords/Root", "Characters/TFT17_Jax/CharacterRecords/Root" }
            }
        }
    }
    0xf1f5b025 = 0x2aa356bc {
        GridData: list2[link] = { 0xbaa3d118, 0xf1c88979, 0xef79c965 }
    }
    0x00a73359 = 0xd545dcdd {
        name: string = "Round8_Yordles"
        champions: list2[embed] = {
            0x51a765d1 {
                Character: string = "TFT16_Kobuko"
                Level: i32 = 2
                Row: i32 = 5
                Col: i32 = 4
                items: list2[string] = { "TFT_Item_WarmogsArmor", "TFT_Item_BlueBuff", "TFT_Item_GuinsoosRageblade" }
                Buffs: list2[embed] = {
                    0xbf062603 {
                        buffName: string = "TFT_PVE_NPCBuff"
                        NextBuffVars: map[string,pointer] = {
                            "Health" = GameModeConstantFloat {
                                mValue: f32 = 2.5
                            }
                            "Health" = GameModeConstantInteger {
                                mValue: i32 = 2
                            }
                            "TechniqueName" = GameModeConstantString {
                                mValue: string = "MERC_LOW"
                            }
                        }
                    }
                }
            }
        }
    }
    0x0426e6bf = 0xd545dcdd {
        name: string = "Round8_Yordles"
        champions: list2[embed] = {
            0x51a765d1 {
                Character: string = "TFT16_Kobuko"
                Level: i32 = 2
                Row: i32 = 5
                Col: i32 = 4
                items: list2[string] = { "TFT_Item_WarmogsArmor", "TFT_Item_BlueBuff", "TFT_Item_GuinsoosRageblade" }
                Buffs: list2[embed] = {
                    0xbf062603 {
                        buffName: string = "TFT_PVE_NPCBuff"
                        NextBuffVars: map[string,pointer] = {
                            "Health" = GameModeConstantFloat {
                                mValue: f32 = 2.5
                            }
                            "Health" = GameModeConstantInteger {
                                mValue: i32 = 2
                            }
                            "TechniqueName" = GameModeConstantString {
                                mValue: string = "MERC_LOW"
                            }
                        }
                    }
                }
            }
        }
    }
    0x05a1c74a = 0xd545dcdd {
        name: string = "Round8_Yordles"
        champions: list2[embed] = {
            0x51a765d1 {
                Character: string = "TFT16_Kobuko"
                Level: i32 = 2
                Row: i32 = 5
                Col: i32 = 4
                items: list2[string] = { "TFT_Item_WarmogsArmor", "TFT_Item_BlueBuff", "TFT_Item_GuinsoosRageblade" }
                Buffs: list2[embed] = {
                    0xbf062603 {
                        buffName: string = "TFT_PVE_NPCBuff"
                        NextBuffVars: map[string,pointer] = {
                            "Health" = GameModeConstantFloat {
                                mValue: f32 = 2.5
                            }
                            "Health" = GameModeConstantInteger {
                                mValue: i32 = 2
                            }
                            "TechniqueName" = GameModeConstantString {
                                mValue: string = "MERC_LOW"
                            }
                        }
                    }
                }
            }
        }
    }
    0xdb57a371 = TftPveData {
        Comps: list2[link] = { 0x567bda46, 0x1e601d84, 0x5d5d07af }
        0xbd2edcd7: map[u8,embed] = {
            0 = 0xa8823dc8 {
                0x31a43617: list2[i32] = { 0, 100000, 200000 }
            }
        }
    }
    0x4a4976e9 = TftPveData {
        Comps: list2[link] = { 0x567bda46, 0x1e601d84, 0x5d5d07af }
        0xbd2edcd7: map[u8,embed] = {
            0 = 0xa8823dc8 {
                0x31a43617: list2[i32] = { 0, 100000, 200000 }
            }
        }
    }
    0xd7b0eb15 = TftPveData {
        Comps: list2[link] = { 0x567bda46, 0x1e601d84, 0x5d5d07af }
        0xbd2edcd7: map[u8,embed] = {
            0 = 0xa8823dc8 {
                0x31a43617: list2[i32] = { 0, 100000, 200000 }
            }
        }
    }
    0x00c79964 = TftCharacterList {
        Characters: list2[link] = { "Characters/TFT6_MercenaryChest", "Characters/TFT7_Vladimir", "Characters/TFT7_Nidalee" }
        0x9836cd87: u8 = 7
    }
    0x03b8209c = TftCharacterList {
        Characters: list2[link] = { "Characters/TFT6_MercenaryChest", "Characters/TFT7_Vladimir", "Characters/TFT7_Nidalee" }
        0x9836cd87: u8 = 7
    }
    0x0d5a8922 = TftCharacterList {
        Characters: list2[link] = { "Characters/TFT6_MercenaryChest", "Characters/TFT7_Vladimir", "Characters/TFT7_Nidalee" }
        0x9836cd87: u8 = 7
    }
    0x3379bbe7 = TftTeamCannonData {
        0xa2cf977c: link = "Characters/TFT_TeamCannon"
        0x7e6c2447: map[i32,u8] = {
            1 = 3
            2 = 3
            3 = 3
        }
        0x7c790dbb: list2[embed] = {
            TftTeamCannonItemExchangeGroup {
                GroupNameHash: hash = 0xccc4a6a5
                0xc14326e0: pointer = 0xe2c36c5c {
                    items: list2[link] = { "Maps/Shipping/Map22/Items/TFT_Item_Spatula", "Maps/Shipping/Map22/Items/TFT_Item_FryingPan" }
                }
                GroupDisplayNameTra: string = "tft_item_type_a_component"
            }
        }
        0xa10aa7e1: list2[embed] = {
            TftTeamCannonItemExchangeGroup {
                GroupNameHash: hash = 0xccc4a6a5
                0xc14326e0: pointer = 0xe2c36c5c {
                    items: list2[link] = { "Maps/Shipping/Map22/Items/TFT_Item_Spatula", "Maps/Shipping/Map22/Items/TFT_Item_FryingPan" }
                }
                GroupDisplayNameTra: string = "tft_item_type_a_component"
            }
        }
        0x0f04526e: i32 = 3
        0x0e623b6b: i32 = 1
        0x594df5dc: link = 0x222756f2
        0x50badf5e: string = "Attack"
        0x76b0808b: string = "Play_sfx_tft_doubleup_cannon_hover"
        0xff86a45c: string = "Play_sfx_tft_doubleup_cannon_load_item"
        0x216b3a2a: string = "Play_sfx_tft_doubleup_cannon_replace_item"
        0xd9aa5cc6: string = "Play_sfx_tft_doubleup_cannon_send_item"
        0x65cc7400: string = "Play_sfx_tft_doubleup_cannon_remove_item"
        0xd2211d89: string = "Play_sfx_tft_doubleup_cannon_cooldown_ready"
        0xdfc07418: string = "Play_sfx_tft_doubleup_cannon_item_ready"
        0x54adb769: string = "Play_sfx_tft_alert_invalidaction"
        0x8770b954: hash = "TFT_DoubleUp_TeamCannon_Active"
        0x1aa4e302: hash = "TFT_DoubleUp_TeamCannon_Active_Glow"
        0x4a34b888: string = "tft_team_cannon_info_status_available"
        0x44186edd: string = "tft_team_cannon_drop_item_to_trade"
        0x642004df: embed = 0xd03de37f {
            MessageTra: string = "tft_team_cannon_champ_send_cooldown"
        }
        0xe2902d6a: embed = 0xd03de37f {
            MessageTra: string = "tft_team_cannon_champ_send_cooldown"
        }
        0xf18a45bd: embed = 0xa3faa7f5 {
            MessageTra: string = "tft_double_up_cannon_cooldownbyunitcost"
        }
        0x949fb0ed: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x9dc7143e: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x09b885c0: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x91c13680: string = "tft_team_cannon_eligible_items"
        0xc492805f: string = "tft_team_cannon_unsupported_unit"
        0x5fa8c2fd: embed = 0x0d6703da {
            MessageTra: string = "tft_double_up_cannon_unsupportedstarlevel"
        }
        0xaa8b3fb6: string = "tft_team_cannon_unsupported_unit"
        0x81ab8092: string = "tft_team_cannon_unsupported_unit"
        0x30e9c19a: embed = 0x0d6703da {
            MessageTra: string = "tft_double_up_cannon_unsupportedstarlevel"
        }
        0xc363ed88: string = "tft_team_cannon_item_trade_hint"
        0xbf072fc1: string = "tft_team_cannon_item_swap_hint"
        0x98b7e581: string = "tft_team_cannon_unit_send_hint"
        0x62ef4bd3: embed = 0x081befb2 {
            MessageTra: string = "tft_team_cannon_activation_round"
        }
        0x0b42906e: embed = 0x081befb2 {
            MessageTra: string = "tft_team_cannon_activation_round"
        }
    }
    0x8cb333e7 = TftTeamCannonData {
        0xa2cf977c: link = "Characters/TFT_TeamCannon"
        0x7e6c2447: map[i32,u8] = {
            1 = 3
            2 = 3
            3 = 3
        }
        0x7c790dbb: list2[embed] = {
            TftTeamCannonItemExchangeGroup {
                GroupNameHash: hash = 0xccc4a6a5
                0xc14326e0: pointer = 0xe2c36c5c {
                    items: list2[link] = { "Maps/Shipping/Map22/Items/TFT_Item_Spatula", "Maps/Shipping/Map22/Items/TFT_Item_FryingPan" }
                }
                GroupDisplayNameTra: string = "tft_item_type_a_component"
            }
        }
        0xa10aa7e1: list2[embed] = {
            TftTeamCannonItemExchangeGroup {
                GroupNameHash: hash = 0xccc4a6a5
                0xc14326e0: pointer = 0xe2c36c5c {
                    items: list2[link] = { "Maps/Shipping/Map22/Items/TFT_Item_Spatula", "Maps/Shipping/Map22/Items/TFT_Item_FryingPan" }
                }
                GroupDisplayNameTra: string = "tft_item_type_a_component"
            }
        }
        0x0f04526e: i32 = 3
        0x0e623b6b: i32 = 1
        0x594df5dc: link = 0x222756f2
        0x50badf5e: string = "Attack"
        0x76b0808b: string = "Play_sfx_tft_doubleup_cannon_hover"
        0xff86a45c: string = "Play_sfx_tft_doubleup_cannon_load_item"
        0x216b3a2a: string = "Play_sfx_tft_doubleup_cannon_replace_item"
        0xd9aa5cc6: string = "Play_sfx_tft_doubleup_cannon_send_item"
        0x65cc7400: string = "Play_sfx_tft_doubleup_cannon_remove_item"
        0xd2211d89: string = "Play_sfx_tft_doubleup_cannon_cooldown_ready"
        0xdfc07418: string = "Play_sfx_tft_doubleup_cannon_item_ready"
        0x54adb769: string = "Play_sfx_tft_alert_invalidaction"
        0x8770b954: hash = "TFT_DoubleUp_TeamCannon_Active"
        0x1aa4e302: hash = "TFT_DoubleUp_TeamCannon_Active_Glow"
        0x4a34b888: string = "tft_team_cannon_info_status_available"
        0x44186edd: string = "tft_team_cannon_drop_item_to_trade"
        0x642004df: embed = 0xd03de37f {
            MessageTra: string = "tft_team_cannon_champ_send_cooldown"
        }
        0xe2902d6a: embed = 0xd03de37f {
            MessageTra: string = "tft_team_cannon_champ_send_cooldown"
        }
        0xf18a45bd: embed = 0xa3faa7f5 {
            MessageTra: string = "tft_double_up_cannon_cooldownbyunitcost"
        }
        0x949fb0ed: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x9dc7143e: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x09b885c0: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x91c13680: string = "tft_team_cannon_eligible_items"
        0xc492805f: string = "tft_team_cannon_unsupported_unit"
        0x5fa8c2fd: embed = 0x0d6703da {
            MessageTra: string = "tft_double_up_cannon_unsupportedstarlevel"
        }
        0xaa8b3fb6: string = "tft_team_cannon_unsupported_unit"
        0x81ab8092: string = "tft_team_cannon_unsupported_unit"
        0x30e9c19a: embed = 0x0d6703da {
            MessageTra: string = "tft_double_up_cannon_unsupportedstarlevel"
        }
        0xc363ed88: string = "tft_team_cannon_item_trade_hint"
        0xbf072fc1: string = "tft_team_cannon_item_swap_hint"
        0x98b7e581: string = "tft_team_cannon_unit_send_hint"
        0x62ef4bd3: embed = 0x081befb2 {
            MessageTra: string = "tft_team_cannon_activation_round"
        }
        0x0b42906e: embed = 0x081befb2 {
            MessageTra: string = "tft_team_cannon_activation_round"
        }
    }
    0x42485d23 = TftTeamCannonData {
        0xa2cf977c: link = "Characters/TFT_TeamCannon"
        0x7e6c2447: map[i32,u8] = {
            1 = 3
            2 = 3
            3 = 3
        }
        0x7c790dbb: list2[embed] = {
            TftTeamCannonItemExchangeGroup {
                GroupNameHash: hash = 0xccc4a6a5
                0xc14326e0: pointer = 0xe2c36c5c {
                    items: list2[link] = { "Maps/Shipping/Map22/Items/TFT_Item_Spatula", "Maps/Shipping/Map22/Items/TFT_Item_FryingPan" }
                }
                GroupDisplayNameTra: string = "tft_item_type_a_component"
            }
        }
        0xa10aa7e1: list2[embed] = {
            TftTeamCannonItemExchangeGroup {
                GroupNameHash: hash = 0xccc4a6a5
                0xc14326e0: pointer = 0xe2c36c5c {
                    items: list2[link] = { "Maps/Shipping/Map22/Items/TFT_Item_Spatula", "Maps/Shipping/Map22/Items/TFT_Item_FryingPan" }
                }
                GroupDisplayNameTra: string = "tft_item_type_a_component"
            }
        }
        0x0f04526e: i32 = 3
        0x0e623b6b: i32 = 1
        0x594df5dc: link = 0x222756f2
        0x50badf5e: string = "Attack"
        0x76b0808b: string = "Play_sfx_tft_doubleup_cannon_hover"
        0xff86a45c: string = "Play_sfx_tft_doubleup_cannon_load_item"
        0x216b3a2a: string = "Play_sfx_tft_doubleup_cannon_replace_item"
        0xd9aa5cc6: string = "Play_sfx_tft_doubleup_cannon_send_item"
        0x65cc7400: string = "Play_sfx_tft_doubleup_cannon_remove_item"
        0xd2211d89: string = "Play_sfx_tft_doubleup_cannon_cooldown_ready"
        0xdfc07418: string = "Play_sfx_tft_doubleup_cannon_item_ready"
        0x54adb769: string = "Play_sfx_tft_alert_invalidaction"
        0x8770b954: hash = "TFT_DoubleUp_TeamCannon_Active"
        0x1aa4e302: hash = "TFT_DoubleUp_TeamCannon_Active_Glow"
        0x4a34b888: string = "tft_team_cannon_info_status_available"
        0x44186edd: string = "tft_team_cannon_drop_item_to_trade"
        0x642004df: embed = 0xd03de37f {
            MessageTra: string = "tft_team_cannon_champ_send_cooldown"
        }
        0xe2902d6a: embed = 0xd03de37f {
            MessageTra: string = "tft_team_cannon_champ_send_cooldown"
        }
        0xf18a45bd: embed = 0xa3faa7f5 {
            MessageTra: string = "tft_double_up_cannon_cooldownbyunitcost"
        }
        0x949fb0ed: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x9dc7143e: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x09b885c0: embed = 0x15e03ef5 {
            MessageTra: string = "tft_team_cannon_expected_item_quality"
        }
        0x91c13680: string = "tft_team_cannon_eligible_items"
        0xc492805f: string = "tft_team_cannon_unsupported_unit"
        0x5fa8c2fd: embed = 0x0d6703da {
            MessageTra: string = "tft_double_up_cannon_unsupportedstarlevel"
        }
        0xaa8b3fb6: string = "tft_team_cannon_unsupported_unit"
        0x81ab8092: string = "tft_team_cannon_unsupported_unit"
        0x30e9c19a: embed = 0x0d6703da {
            MessageTra: string = "tft_double_up_cannon_unsupportedstarlevel"
        }
        0xc363ed88: string = "tft_team_cannon_item_trade_hint"
        0xbf072fc1: string = "tft_team_cannon_item_swap_hint"
        0x98b7e581: string = "tft_team_cannon_unit_send_hint"
        0x62ef4bd3: embed = 0x081befb2 {
            MessageTra: string = "tft_team_cannon_activation_round"
        }
        0x0b42906e: embed = 0x081befb2 {
            MessageTra: string = "tft_team_cannon_activation_round"
        }
    }
    0xdf2d89d0 = TftMissionList {
        missions: list2[string] = { "PlayAnyGame", "PlayTFT", "WinTFT" }
    }
    0xe82d97fb = TftMissionList {
        missions: list2[string] = { "PlayAnyGame", "PlayTFT", "WinTFT" }
    }
    0xe92d998e = TftMissionList {
        missions: list2[string] = { "PlayAnyGame", "PlayTFT", "WinTFT" }
    }
    0xdb23f545 = MapAudioDataProperties {
        BaseData: link = 0x78818a33
        bankUnits: list2[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
        FeaturesList: list2[link] = { 0xac9eb036, 0x779242b5, 0x2636fc6f }
        objectPath: hash = 0xdb23f545
        PcMixEvent: string = "Set_State_TFT_Mix_PC"
        MobileMixEvent: string = "Set_State_TFT_Mix_Mobile"
    }
    0x78818a33 = MapAudioDataProperties {
        BaseData: link = 0x78818a33
        bankUnits: list2[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
        FeaturesList: list2[link] = { 0xac9eb036, 0x779242b5, 0x2636fc6f }
        objectPath: hash = 0xdb23f545
        PcMixEvent: string = "Set_State_TFT_Mix_PC"
        MobileMixEvent: string = "Set_State_TFT_Mix_Mobile"
    }
    0x001bbf8b = BankUnitList {
        bankUnits: list[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
    }
    0x011f58d4 = BankUnitList {
        bankUnits: list[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
    }
    0x027b874f = BankUnitList {
        bankUnits: list[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
    }
    "Maps/Shipping/Map22/MapSkins/CarouselSet12" = MapSkin {
        name: string = "CarouselSet12"
        mMapContainerLink: string = "Maps/MapGeometry/Map22/Carousel_Set12"
        mMinimapBackgroundConfig: embed = MinimapBackgroundConfig {
            mDefaultTextureName: file = 0x1635500bd8361d93
        }
        mMapObjectsCFG: string = "ASSETS/Maps/Deprecated/Map22/CFG/ObjectCFG.cfg"
        mNavigationMesh: string = "ASSETS/Maps/NavGrid/Map22/AIPath2.aimesh_ngrid"
        mWorldParticlesINI: string = "ASSETS/Maps/Particles/Deprecated/Map22/ParticlesTFT.ini"
        mResourceResolvers: list[link] = { "Maps/Shipping/Map22/MapSkins/Default/Resources" }
        objectPath: hash = "Maps/Shipping/Map22/MapSkins/CarouselSet12"
    }
    "Maps/Shipping/Map22/MapSkins/CarouselSet11" = MapSkin {
        name: string = "CarouselSet12"
        mMapContainerLink: string = "Maps/MapGeometry/Map22/Carousel_Set12"
        mMinimapBackgroundConfig: embed = MinimapBackgroundConfig {
            mDefaultTextureName: file = 0x1635500bd8361d93
        }
        mMapObjectsCFG: string = "ASSETS/Maps/Deprecated/Map22/CFG/ObjectCFG.cfg"
        mNavigationMesh: string = "ASSETS/Maps/NavGrid/Map22/AIPath2.aimesh_ngrid"
        mWorldParticlesINI: string = "ASSETS/Maps/Particles/Deprecated/Map22/ParticlesTFT.ini"
        mResourceResolvers: list[link] = { "Maps/Shipping/Map22/MapSkins/Default/Resources" }
        objectPath: hash = "Maps/Shipping/Map22/MapSkins/CarouselSet12"
    }
    "Maps/Shipping/Map22/MapSkins/CarouselSet10" = MapSkin {
        name: string = "CarouselSet12"
        mMapContainerLink: string = "Maps/MapGeometry/Map22/Carousel_Set12"
        mMinimapBackgroundConfig: embed = MinimapBackgroundConfig {
            mDefaultTextureName: file = 0x1635500bd8361d93
        }
        mMapObjectsCFG: string = "ASSETS/Maps/Deprecated/Map22/CFG/ObjectCFG.cfg"
        mNavigationMesh: string = "ASSETS/Maps/NavGrid/Map22/AIPath2.aimesh_ngrid"
        mWorldParticlesINI: string = "ASSETS/Maps/Particles/Deprecated/Map22/ParticlesTFT.ini"
        mResourceResolvers: list[link] = { "Maps/Shipping/Map22/MapSkins/Default/Resources" }
        objectPath: hash = "Maps/Shipping/Map22/MapSkins/CarouselSet12"
    }
    0x00a3c128 = TftDropRateTable {
        mDropRatesByLevel: list[embed] = {
            TftDropRates {
                0xbcf1e6a6: list2[f32] = { 1, 0, 0.75 }
            }
        }
        0x4f7d4b97: i8 = 6
    }
    0x01a3c2bb = TftDropRateTable {
        mDropRatesByLevel: list[embed] = {
            TftDropRates {
                0xbcf1e6a6: list2[f32] = { 1, 0, 0.75 }
            }
        }
        0x4f7d4b97: i8 = 6
    }
    0x01a60152 = TftDropRateTable {
        mDropRatesByLevel: list[embed] = {
            TftDropRates {
                0xbcf1e6a6: list2[f32] = { 1, 0, 0.75 }
            }
        }
        0x4f7d4b97: i8 = 6
    }
    0x00caac55 = TFTStatData {
        mName: string = "RoundStreakLength"
        mType: u32 = 7
        mContext: u32 = 1
        mLifetime: u32 = 2
        mCollectors: i32 = 2
    }
    0x0ce86f09 = TFTStatData {
        mName: string = "RoundStreakLength"
        mType: u32 = 7
        mContext: u32 = 1
        mLifetime: u32 = 2
        mCollectors: i32 = 2
    }
    0x0eefbda8 = TFTStatData {
        mName: string = "RoundStreakLength"
        mType: u32 = 7
        mContext: u32 = 1
        mLifetime: u32 = 2
        mCollectors: i32 = 2
    }
    "Maps/Shipping/Map22/Rounds/TFT11_Round_Encounter_PostFirstCarousel" = TFTRoundData {
        mName: string = "TFT11_Round_Encounter_PostFirstCarousel"
        mIconPath: file = 0x8240bfc0c9482df4
        mDisplayNameTra: string = "tft7_round_name_TreasureDragon"
        mDefaultTooltipTra: string = "stageUI_hover_treasuredragon_label"
        mRoundUpcomingIconPath: file = 0xc3306fd7c98450db
        mRoundActiveIconPath: file = 0x7ee1fc8239d92a72
        mRoundResultNoneIconPath: file = 0x6a9c6eeec9f0e0cb
        mRoundResultWinIconPath: file = 0xb6cf0a6977a06440
        mRoundResultLossIconPath: file = 0xddb7e2d09fc50986
        mPlanningArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mPlanning: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mPlanningDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombatArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombat: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombatDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mScriptData: map[string,pointer] = {
            "RoundType" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "DoNotTriggerRoundStartActions" = GameModeConstantBool {
                mValue: bool = true
            }
            "ArmoryTimeout" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "ChanceToHaveArmory" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "ForcedPortals" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
        mStateTooltipsTra: map[u32,string] = {
            1 = "stageUI_hover_victory_label"
            2 = "stageUI_hover_defeat_label"
            3 = "stageUI_hover_draw_label"
        }
        mRoundResultDrawIconPath: file = 0xb0b8e0d77d633cf8
        mDraftArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDraft: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDraftDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        CombatArtCleanup: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDescriptionTra: string = "TFTEventER_Encounter_Tribunal_Round_Tooltip"
    }
    "Maps/Shipping/Map22/Rounds/TFT13_Round_HextechTower" = TFTRoundData {
        mName: string = "TFT11_Round_Encounter_PostFirstCarousel"
        mIconPath: file = 0x8240bfc0c9482df4
        mDisplayNameTra: string = "tft7_round_name_TreasureDragon"
        mDefaultTooltipTra: string = "stageUI_hover_treasuredragon_label"
        mRoundUpcomingIconPath: file = 0xc3306fd7c98450db
        mRoundActiveIconPath: file = 0x7ee1fc8239d92a72
        mRoundResultNoneIconPath: file = 0x6a9c6eeec9f0e0cb
        mRoundResultWinIconPath: file = 0xb6cf0a6977a06440
        mRoundResultLossIconPath: file = 0xddb7e2d09fc50986
        mPlanningArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mPlanning: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mPlanningDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombatArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombat: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombatDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mScriptData: map[string,pointer] = {
            "RoundType" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "DoNotTriggerRoundStartActions" = GameModeConstantBool {
                mValue: bool = true
            }
            "ArmoryTimeout" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "ChanceToHaveArmory" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "ForcedPortals" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
        mStateTooltipsTra: map[u32,string] = {
            1 = "stageUI_hover_victory_label"
            2 = "stageUI_hover_defeat_label"
            3 = "stageUI_hover_draw_label"
        }
        mRoundResultDrawIconPath: file = 0xb0b8e0d77d633cf8
        mDraftArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDraft: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDraftDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        CombatArtCleanup: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDescriptionTra: string = "TFTEventER_Encounter_Tribunal_Round_Tooltip"
    }
    0x05145570 = TFTRoundData {
        mName: string = "TFT11_Round_Encounter_PostFirstCarousel"
        mIconPath: file = 0x8240bfc0c9482df4
        mDisplayNameTra: string = "tft7_round_name_TreasureDragon"
        mDefaultTooltipTra: string = "stageUI_hover_treasuredragon_label"
        mRoundUpcomingIconPath: file = 0xc3306fd7c98450db
        mRoundActiveIconPath: file = 0x7ee1fc8239d92a72
        mRoundResultNoneIconPath: file = 0x6a9c6eeec9f0e0cb
        mRoundResultWinIconPath: file = 0xb6cf0a6977a06440
        mRoundResultLossIconPath: file = 0xddb7e2d09fc50986
        mPlanningArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mPlanning: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mPlanningDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombatArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombat: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mCombatDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mScriptData: map[string,pointer] = {
            "RoundType" = GameModeConstantString {
                mValue: string = "MERC_LOW"
            }
            "DoNotTriggerRoundStartActions" = GameModeConstantBool {
                mValue: bool = true
            }
            "ArmoryTimeout" = GameModeConstantInteger {
                mValue: i32 = 2
            }
            "ChanceToHaveArmory" = GameModeConstantFloat {
                mValue: f32 = 2.5
            }
            "ForcedPortals" = GameModeConstantStringVector {
                mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
            }
        }
        mStateTooltipsTra: map[u32,string] = {
            1 = "stageUI_hover_victory_label"
            2 = "stageUI_hover_defeat_label"
            3 = "stageUI_hover_draw_label"
        }
        mRoundResultDrawIconPath: file = 0xb0b8e0d77d633cf8
        mDraftArrival: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDraft: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDraftDeparture: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        CombatArtCleanup: embed = TFTPhaseData {
            mEnabled: bool = true
            mDuration: f32 = 20
            mDisplay: u32 = 6
            mLabel: string = "TFT_phase_title_shopping"
            mAnnouncementData: link = 0x4ee91d87
        }
        mDescriptionTra: string = "TFTEventER_Encounter_Tribunal_Round_Tooltip"
    }
    0x109d6820 = TFTCharacterRoleData {
        name: string = "ADCasterMana"
        Icon: hash = "ClientStates/Gameplay/UX/TFT/TFTCharacterRoleCard/UIBase/TFT_CharacterRoleCard/IconTextures/ADCaster"
        CharacterRoleNameTra: string = "TFT_CharacterRole_Champ_ADCaster_Name"
        ItemRoleNameTra: string = "TFT_CharacterRole_Item_ADCaster_Name"
        DescriptionTra: string = "TFT_CharacterRole_Item_ADCaster_Desc"
        items: list2[hash] = { "Maps/Shipping/Map22/Items/TFT_Item_SpearOfShojin", "Maps/Shipping/Map22/Items/TFT_Item_InfinityEdge", "Maps/Shipping/Map22/Items/TFT_Item_Deathblade" }
        RolesRevampedCharacterRoleNameTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Name"
        RolesRevampedItemRoleNameTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Name"
        RolesRevampedDescriptionTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Description"
    }
    0x1194180f = TFTCharacterRoleData {
        name: string = "ADCasterMana"
        Icon: hash = "ClientStates/Gameplay/UX/TFT/TFTCharacterRoleCard/UIBase/TFT_CharacterRoleCard/IconTextures/ADCaster"
        CharacterRoleNameTra: string = "TFT_CharacterRole_Champ_ADCaster_Name"
        ItemRoleNameTra: string = "TFT_CharacterRole_Item_ADCaster_Name"
        DescriptionTra: string = "TFT_CharacterRole_Item_ADCaster_Desc"
        items: list2[hash] = { "Maps/Shipping/Map22/Items/TFT_Item_SpearOfShojin", "Maps/Shipping/Map22/Items/TFT_Item_InfinityEdge", "Maps/Shipping/Map22/Items/TFT_Item_Deathblade" }
        RolesRevampedCharacterRoleNameTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Name"
        RolesRevampedItemRoleNameTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Name"
        RolesRevampedDescriptionTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Description"
    }
    0x14a36a9c = TFTCharacterRoleData {
        name: string = "ADCasterMana"
        Icon: hash = "ClientStates/Gameplay/UX/TFT/TFTCharacterRoleCard/UIBase/TFT_CharacterRoleCard/IconTextures/ADCaster"
        CharacterRoleNameTra: string = "TFT_CharacterRole_Champ_ADCaster_Name"
        ItemRoleNameTra: string = "TFT_CharacterRole_Item_ADCaster_Name"
        DescriptionTra: string = "TFT_CharacterRole_Item_ADCaster_Desc"
        items: list2[hash] = { "Maps/Shipping/Map22/Items/TFT_Item_SpearOfShojin", "Maps/Shipping/Map22/Items/TFT_Item_InfinityEdge", "Maps/Shipping/Map22/Items/TFT_Item_Deathblade" }
        RolesRevampedCharacterRoleNameTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Name"
        RolesRevampedItemRoleNameTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Name"
        RolesRevampedDescriptionTra: string = "TFT_CharacterRole_RolesRevamped_HFighter_Description"
    }
    0x05bb520f = TftStageUiData {
        name: string = "TFTEVENT_LNY23Info"
        StageIconPath: file = 0xe597b408f59a6b64
        TooltipDescriptionTra: string = "TFTEVENT_LNY23InfoTooltip_Description"
        TooltipTitleTra: string = "TFTEVENT_LNY23InfoTooltip_Title"
    }
    0x0aef94c5 = TftStageUiData {
        name: string = "TFTEVENT_LNY23Info"
        StageIconPath: file = 0xe597b408f59a6b64
        TooltipDescriptionTra: string = "TFTEVENT_LNY23InfoTooltip_Description"
        TooltipTitleTra: string = "TFTEVENT_LNY23InfoTooltip_Title"
    }
    0x0c86daa4 = TftStageUiData {
        name: string = "TFTEVENT_LNY23Info"
        StageIconPath: file = 0xe597b408f59a6b64
        TooltipDescriptionTra: string = "TFTEVENT_LNY23InfoTooltip_Description"
        TooltipTitleTra: string = "TFTEVENT_LNY23InfoTooltip_Title"
    }
    0x06f749c8 = TFTAttachmentSlotStyleData {
        mName: string = "GoldenBorder"
        mOverlayIconPath: file = 0x2e21f0027e01b025
        mSubtextTra: string = "TFT_itemslot_generic_text"
    }
    0x0fb25ff1 = TFTAttachmentSlotStyleData {
        mName: string = "GoldenBorder"
        mOverlayIconPath: file = 0x2e21f0027e01b025
        mSubtextTra: string = "TFT_itemslot_generic_text"
    }
    0x1200215d = TFTAttachmentSlotStyleData {
        mName: string = "GoldenBorder"
        mOverlayIconPath: file = 0x2e21f0027e01b025
        mSubtextTra: string = "TFT_itemslot_generic_text"
    }
    0x0a6a8240 = TFTAnnouncementData {
        mIconPath: file = 0xdc83124594986b49
        mTitleTra: string = "TFT3_GameVariation_StartingItems_Announce"
        mDuration: f32 = 5
        mDelay: f32 = 6.5
        AnimatedIcon: hash = "TFT_UI_Announcements_IconPlanning"
        0x1ccc919a: hash = 0x59115022
    }
    0x10e04936 = TFTAnnouncementData {
        mIconPath: file = 0xdc83124594986b49
        mTitleTra: string = "TFT3_GameVariation_StartingItems_Announce"
        mDuration: f32 = 5
        mDelay: f32 = 6.5
        AnimatedIcon: hash = "TFT_UI_Announcements_IconPlanning"
        0x1ccc919a: hash = 0x59115022
    }
    0x21d4c210 = TFTAnnouncementData {
        mIconPath: file = 0xdc83124594986b49
        mTitleTra: string = "TFT3_GameVariation_StartingItems_Announce"
        mDuration: f32 = 5
        mDelay: f32 = 6.5
        AnimatedIcon: hash = "TFT_UI_Announcements_IconPlanning"
        0x1ccc919a: hash = 0x59115022
    }
    0x0d748750 = SurrenderData {
        mTypeData: map[u8,embed] = {
            0 = SurrenderTypeData {
                VoteTimeout: f32 = 30
                windowLength: f32 = 30
                startTime: f32 = 600
                percentageRequired: f32 = 0.3
                StartTimeWithAfk: f32 = 210
            }
        }
    }
    0x0f8bdfea = ExperienceModData {
        mPlayerMinionSplitXp: list[f32] = { 0.93, 0.58, 0.386 }
    }
    0x1586090e = GameModeConstants {
        mGroups: map[hash,embed] = {
            "Misc" = GameModeConstantsGroup {
                mConstants: map[hash,pointer] = {
                    0xba1327fc = GameModeConstantFloat {
                        mValue: f32 = 2.5
                    }
                    "SuppressRunesMasteriesPerks" = GameModeConstantBool {
                        mValue: bool = true
                    }
                    "LoadscreenSettingsFile" = GameModeConstantString {
                        mValue: string = "MERC_LOW"
                    }
                    "aiExp_bonusExpLaneLevelDeltaMin" = GameModeConstantInteger {
                        mValue: i32 = 2
                    }
                    "OverrideStartingCameraPosition" = GameModeConstantVector3f {
                        mValue: vec3 = { 0, 0.08, 0 }
                    }
                    "pv_PhysicalVampModifiedDamageTags" = GameModeConstantStringVector {
                        mValue: list[string] = { "TFT15_HiddenTech_ShatterSweep", "TFT15_HiddenTech_ArcaneRend", "TFT15_HiddenTech_LimitBreak" }
                    }
                }
            }
        }
    }
    0x19298643 = DeathTimes {
        mTimeDeadPerLevel: list[f32] = { 25000 }
    }
    0x4cb79a04 = TFTStreakData {
        mWinstreaks: list[embed] = {
            TFTStreak {
                mMinimumStreakLength: option[u32] = 2
                mMaximumStreakLength: option[u32] = 4
                mGoldRewardAmount: u32 = 1
                mStreakFormat: string = "TFT_bounded_streaksize"
            }
        }
        mLossStreaks: list[embed] = {
            TFTStreak {
                mMinimumStreakLength: option[u32] = 2
                mMaximumStreakLength: option[u32] = 4
                mGoldRewardAmount: u32 = 1
                mStreakFormat: string = "TFT_bounded_streaksize"
            }
        }
    }
    0x844a7922 = GlobalStatsUIData {
        mStatUIData: map[u8,embed] = {
            0 = StatUIData {
                mName: string = "AbilityPower"
                mAbbreviation: string = "AP"
                mDisplayType: u8 = 2
                mIconKey: string = "%i:scaleAP%"
                mScalingTagKey: string = "scaleAP"
            }
        }
        NewStatUiData: map[u8,embed] = {
            0 = StatUIData {
                mName: string = "AbilityPower"
                mAbbreviation: string = "AP"
                mDisplayType: u8 = 2
                mIconKey: string = "%i:scaleAP%"
                mScalingTagKey: string = "scaleAP"
            }
        }
        BaseOutputIconModifier: string = "Tooltip_StatsUIData_BaseIconModifier"
        BonusOutputIconModifier: string = "Tooltip_StatsUIData_BonusIconModifier"
        mNumberStyle: string = "Tooltip_StatsUIData_NumberStyle"
        mNumberStylePercent: string = "Tooltip_StatsUIData_NumberStylePercent"
        mNumberStyleBonus: string = "Tooltip_StatsUIData_NumberStyleBonus"
        mNumberStyleBonusPercent: string = "Tooltip_StatsUIData_NumberStyleBonusPercent"
        FormulaPartStyleBonus: string = "Tooltip_StatsUIData_FormulaPartStyleBonus"
        FormulaPartStyleBonusPercent: string = "Tooltip_StatsUIData_FormulaPartStyleBonusPercent"
        FormulaPartStyle: string = "Tooltip_StatsUIData_FormulaPartStyle"
        FormulaPartStylePercent: string = "Tooltip_StatsUIData_FormulaPartStylePercent"
        FormulaPartRangeStyleBonus: string = "Tooltip_StatsUIData_FormulaPartRangeStyleBonus"
        FormulaPartRangeStyleBonusPercent: string = "Tooltip_StatsUIData_FormulaPartRangeStyleBonusPercent"
        FormulaPartRangeStyle: string = "Tooltip_StatsUIData_FormulaPartRangeStyle"
        FormulaPartRangeStylePercent: string = "Tooltip_StatsUIData_FormulaPartRangeStylePercent"
        mNumberStyleTotalAndCoefficient: string = "Tooltip_StatsUIData_NumberStyleTotalAndCoefficient"
        mNumberStyleTotalAndCoefficientPercent: string = "Tooltip_StatsUIData_NumberStyleTotalAndCoefficientPercent"
        NumberStyleTotalAndScalingIcons: string = "Tooltip_StatsUIData_NumberStyleTotalAndScalingIcons"
        NumberStyleTotalAndFormula: string = "Tooltip_StatsUIData_NumberStyleTotalAndFormula"
        mManaIconKey: string = "%i:scaleMana%"
        mManaScalingTagKey: string = "scaleMana"
        mCharLevelScalingTagKey: string = "scaleLevel"
        CharLevelIconKey: string = "%i:scaleLevel%"
    }
    0xa9927ea6 = ExperienceCurveData {
        mExperienceRequiredPerLevel: list[f32] = { 280, 660, 1140 }
        mExperienceGrantedForKillPerLevel: list[f32] = { 42, 114, 186 }
        mExperienceGrantedMultForSharedKillPerLevel: list[f32] = { 0.666, 0.82, 1 }
        LevelDifferenceExperienceMultiplierPerLevel: list[f32] = { 0.16 }
    }
    0xeada9dc7 = GameModeDefaultStats {
        DefaultCharacterStats: embed = StatFormulaDataList {
            StatFormulas: map[u8,embed] = {
                0 = StatFormulaData {
                    StatComponents: map[u8,f32] = {
                        0 = 0
                        1 = 0
                        2 = 0
                    }
                }
            }
        }
    }
    0x191c3d2d = FeatureAudioDataProperties {
        bankUnits: list2[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
        music: embed = MusicAudioDataProperties {
            themeMusicID: string = "Play_mus_map22_phase_select_5YR_Set17"
            GameStartEvent: string = "Set_State_Music_Phase_GameIntro"
            GameQuitEvent: string = "Reset_TFT_BusVolume_All"
            victoryBannerSound: string = "Play_sfx_tft_misc_banner_victory"
            defeatBannerSound: string = "Play_sfx_tft_misc_banner_defeat"
            victoryMusicID: string = "Set_State_Music_Phase_Victory"
            themeMusicTransitionID: string = "Play_mus_map11_phase_select_base_transition"
            legacyThemeMusicID: string = "Play_mus_map01_phase_select_base"
            legacyThemeMusicTransitionID: string = "Play_mus_map01_phase_select_base_transition"
            defeatMusicID: string = "Play_mus_map11_phase_defeat_base"
            ambientEvent: string = "Play_sfx_Env_Map11_Ambience"
        }
        feature: hash = 0x07ca9351
        objectPath: hash = 0x191c3d2d
    }
    0x2336f7b6 = FeatureAudioDataProperties {
        bankUnits: list2[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
        music: embed = MusicAudioDataProperties {
            themeMusicID: string = "Play_mus_map22_phase_select_5YR_Set17"
            GameStartEvent: string = "Set_State_Music_Phase_GameIntro"
            GameQuitEvent: string = "Reset_TFT_BusVolume_All"
            victoryBannerSound: string = "Play_sfx_tft_misc_banner_victory"
            defeatBannerSound: string = "Play_sfx_tft_misc_banner_defeat"
            victoryMusicID: string = "Set_State_Music_Phase_Victory"
            themeMusicTransitionID: string = "Play_mus_map11_phase_select_base_transition"
            legacyThemeMusicID: string = "Play_mus_map01_phase_select_base"
            legacyThemeMusicTransitionID: string = "Play_mus_map01_phase_select_base_transition"
            defeatMusicID: string = "Play_mus_map11_phase_defeat_base"
            ambientEvent: string = "Play_sfx_Env_Map11_Ambience"
        }
        feature: hash = 0x07ca9351
        objectPath: hash = 0x191c3d2d
    }
    0x2636fc6f = FeatureAudioDataProperties {
        bankUnits: list2[embed] = {
            BankUnit {
                name: string = "SightWard_Skin140"
                bankPath: list[string] = { "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_audio.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin140_events.bnk", "ASSETS/Sounds/Wwise2016/SFX/Shared/ITEMS_SightWard_Skin253_audio.bnk" }
                Events: list[string] = { "Play_sfx_hud_base_tft_combatrecap_close", "Play_sfx_hud_base_tft_combatrecap_open", "Play_sfx_hud_base_tft_elimination_leave_click" }
                voiceOver: bool = true
            }
        }
        music: embed = MusicAudioDataProperties {
            themeMusicID: string = "Play_mus_map22_phase_select_5YR_Set17"
            GameStartEvent: string = "Set_State_Music_Phase_GameIntro"
            GameQuitEvent: string = "Reset_TFT_BusVolume_All"
            victoryBannerSound: string = "Play_sfx_tft_misc_banner_victory"
            defeatBannerSound: string = "Play_sfx_tft_misc_banner_defeat"
            victoryMusicID: string = "Set_State_Music_Phase_Victory"
            themeMusicTransitionID: string = "Play_mus_map11_phase_select_base_transition"
            legacyThemeMusicID: string = "Play_mus_map01_phase_select_base"
            legacyThemeMusicTransitionID: string = "Play_mus_map01_phase_select_base_transition"
            defeatMusicID: string = "Play_mus_map11_phase_defeat_base"
            ambientEvent: string = "Play_sfx_Env_Map11_Ambience"
        }
        feature: hash = 0x07ca9351
        objectPath: hash = 0x191c3d2d
    }
    0x2e12b5cb = FogOfWarProperties {
        MutatorToTextureMap: map[string,file] = {
            "Base" = 0x23e9e76cb6e917dc
        }
    }
    0x35f262df = TFTNotificationData {
        mName: string = "LevelUp_Level10"
        mToplineTra: string = "TFT_notifications_level_10_topline"
        mIconPath: file = 0xc34ead6f17ef18dd
        mBottomlineTra: string = "tft_pve_score_increment"
        mBottomLineIcon1Path: file = 0xf097b6cfc7a96a2f
        mBottomLineIcon2Path: file = 0xf097b6cfc7a96a2f
        mDurationSeconds: f32 = 5
        mBottomLineIcon3Path: file = 0x48b3795b6334ee68
    }
    0x3fd955af = TFTNotificationData {
        mName: string = "LevelUp_Level10"
        mToplineTra: string = "TFT_notifications_level_10_topline"
        mIconPath: file = 0xc34ead6f17ef18dd
        mBottomlineTra: string = "tft_pve_score_increment"
        mBottomLineIcon1Path: file = 0xf097b6cfc7a96a2f
        mBottomLineIcon2Path: file = 0xf097b6cfc7a96a2f
        mDurationSeconds: f32 = 5
        mBottomLineIcon3Path: file = 0x48b3795b6334ee68
    }
    0x4236ab3e = TFTNotificationData {
        mName: string = "LevelUp_Level10"
        mToplineTra: string = "TFT_notifications_level_10_topline"
        mIconPath: file = 0xc34ead6f17ef18dd
        mBottomlineTra: string = "tft_pve_score_increment"
        mBottomLineIcon1Path: file = 0xf097b6cfc7a96a2f
        mBottomLineIcon2Path: file = 0xf097b6cfc7a96a2f
        mDurationSeconds: f32 = 5
        mBottomLineIcon3Path: file = 0x48b3795b6334ee68
    }
    0x37306760 = TFTBotLoadoutConfiguration {
        CompanionBuckets: list[embed] = {
            TFTCompanionBucket {
                companions: list[hash] = { 0xa919821e, 0xcd553f87, 0xce55411a }
            }
        }
        mapSkins: list[hash] = { "Loadouts/TFTMapSkins/Base", "Loadouts/TFTMapSkins/Base_A", "Loadouts/TFTMapSkins/Base_B" }
    }
    0x42fa9bd8 = TFTBotLoadoutConfiguration {
        CompanionBuckets: list[embed] = {
            TFTCompanionBucket {
                companions: list[hash] = { 0xa919821e, 0xcd553f87, 0xce55411a }
            }
        }
        mapSkins: list[hash] = { "Loadouts/TFTMapSkins/Base", "Loadouts/TFTMapSkins/Base_A", "Loadouts/TFTMapSkins/Base_B" }
    }
    0x4080ff97 = 0x00a6a35b {}
    "Maps/Shipping/Map22/Modes/TFT" = GameModeMapData {
        mModeName: hash = "TFT"
        ConfigsClient: list2[link] = { 0xcb049239, 0x8d2df704 }
        mChampionLists: list2[link] = { 0x05009a47 }
        mMinionAiScriptOverride: string = "Idle.lua"
        mCursorConfig: hash = "UX/HUD/Globals/CursorConfig"
        mCursorConfigUpdate: hash = "UX/HUD/Globals/CursorConfigUpdate"
        mStatsUiData: link = 0x844a7922
        ItemShopEnabled: bool = false
        mExperienceCurveData: link = 0xa9927ea6
        mExperienceModData: link = 0x0f8bdfea
        mDeathTimes: link = 0x19298643
        mGameModeConstants: link = 0x1586090e
        mGameplayConfig: link = 0xa6506f8a
        DefaultRespawnPoints: link = 0x5ec67f3f
        mSurrenderSettings: link = 0x0d748750
        mAutoItemPurchasingConfig: link = 0xa3c25554
    }
    0x86263067 = TftUnitPropertyNames {
        ForceLookAtCamera: link = 0x19a1454a
        IgnoreLookAtCamera: link = 0x244e7547
        RerollTraitCounter: link = 0x9029a9fe
        RerollTraitLastCombatActive: link = 0x4974ac00
        CharacterRoleOverride: link = 0xf79c2596
        UnitGoldValue: link = 0x2e623ba3
        IsEphemeral: link = 0x6ce34bef
        EnableCustomFacingDuringMove: link = 0xfd95350e
        AllowItemDrops: link = 0x198873a3
        IsNPC: link = 0x8ea3463b
        IsOverflow: link = 0xcbfe7272
        0xd091d5cb: link = 0xd338e314
        DoesNotContributeTraits: link = 0x89a91000
        DoesNotReceiveTraits: link = 0x062aa1fe
        SwapMaterial: link = 0x709ec9d2
        ArmoryBribeGold: link = 0xc6108873
        ArmoryBribeItem: link = 0x13ecd06e
        ItemIconDecorator: link = 0x7881b7ab
        AdditionalBoardContribution: link = 0x9c2e6fbd
        0x483d8f75: link = 0x5505bc2c
    }
    0x9fcfd7a6 = TFTModeData {
        DefaultSetData: link = "Maps/Shipping/Map22/Sets/TFTSet18"
        0xe70d00d3: link = "Maps/Shipping/Map22/Sets/TFTSet18"
        EventSetData: link = "Maps/Shipping/Map22/Sets/TFTSet17"
        ActiveSets: list2[link] = { "Maps/Shipping/Map22/Sets/TFTSetTutorial", "Maps/Shipping/Map22/Sets/TFTSetEventCT", "Maps/Shipping/Map22/Sets/TFTSet17" }
        mDragData: embed = TFTDragData {
            mDragSoundEvent: string = "Play_sfx_tft_action_object_pickup"
            mDropSoundEvent: string = "Play_sfx_tft_action_object_drop"
            0x1bf1c074: hash = "TFT17_Vex_FormSwapper_Hex_Frontline"
            0x9348d506: hash = "TFT17_Vex_FormSwapper_Hex_Backline"
            mGroupProperties: list[embed] = {
                TftDragDropGroupProperty {
                    DragGroup: u32 = 8
                    DropHoverAnimName: string = ""
                    DropHoverEndAnimName: string = ""
                    HoverStartVfxName: string = "TFT15_Trait_ElTigre_Timer"
                    AnimationThreshold: f32 = 0.8
                    DropThreshold: f32 = 0.9
                    0x7f78e1a0: bool = true
                    0xbf58859f: bool = true
                }
            }
            mHoldToHover: bool = true
            mHoldToDrag: bool = true
            mTapToDrag: bool = false
            mClickTimeMul: f32 = 0.001
            mClickDistanceMul: f32 = 2
        }
        mMobileDragData: embed = TFTDragData {
            mDragSoundEvent: string = "Play_sfx_tft_action_object_pickup"
            mDropSoundEvent: string = "Play_sfx_tft_action_object_drop"
            0x1bf1c074: hash = "TFT17_Vex_FormSwapper_Hex_Frontline"
            0x9348d506: hash = "TFT17_Vex_FormSwapper_Hex_Backline"
            mGroupProperties: list[embed] = {
                TftDragDropGroupProperty {
                    DragGroup: u32 = 8
                    DropHoverAnimName: string = ""
                    DropHoverEndAnimName: string = ""
                    HoverStartVfxName: string = "TFT15_Trait_ElTigre_Timer"
                    AnimationThreshold: f32 = 0.8
                    DropThreshold: f32 = 0.9
                    0x7f78e1a0: bool = true
                    0xbf58859f: bool = true
                }
            }
            mHoldToHover: bool = true
            mHoldToDrag: bool = true
            mTapToDrag: bool = false
            mClickTimeMul: f32 = 0.001
            mClickDistanceMul: f32 = 2
        }
        mBotLoadoutConfig: link = 0x42fa9bd8
        0x5ea769f9: link = 0x37306760
        TftPlaybookDefault: hash = "Loadouts/TFTPlaybooks/Poro"
        mTftMapSkinDefault: hash = "Loadouts/TFTMapSkins/Base"
        mTftDamageSkinDefault: hash = "Loadouts/TFTDamageSkins/Default/TFTDamageSkinDefault"
        TftZoomSkinDefault: hash = "Loadouts/TFTZoomSkins/DefaultZoom"
        mDefaultTftCompanion: hash = 0xa919821e
        mTutorialTftCompanion: hash = 0xb24a8f53
        HexToRangeMap: list[embed] = {
            TftHexToRangeTranslation {
                HexNumber: u32 = 1
                RawRange: f32 = 180
            }
        }
        ItemTagOptions: list2[hash] = { 0xd30ba8ed, 0xebcd1bac, 0x6ef5c598 }
        EncounterTagOptions: list[hash] = { 0x42a85b31, 0xbcbd20b3, 0xde0f3358 }
        0x60461abf: list2[hash] = { 0x7013d630, 0x0c285a89, "utility" }
        0xb1725d57: map[hash,string] = {
            "Health" = "%i:scaleHealth% +@Value@"
            "Mana" = "%i:scaleMana% +@Value@"
            "AD" = "%i:scaleAD% +@Value*100@%"
        }
        0xaa2d04d9: string = "standalone_common_TeamPlanner_DefaultTeamName"
        0x3d387ab1: string = "standalone_common_TeamPlanner_DefaultTeamNameNumbered"
        NumRoundsLossForgiven: u32 = 1
        SurrenderAfkAutoVoteThresholdSec: f32 = 180
        FinisherLocatorName: string = "FinisherLocator"
        0x4527cab3: hash = 0xcb623707
    }
    0x8d2df704 = 0x7169f36b {
        0x0bbfe2a3: bool = false
    }
    0xcb049239 = 0x60e2ec74 {
        LoadScreenTipConfiguration: link = 0xd5b1a6ea
        LoadingScreenBackground: file = 0x15e6d74db3689a0a
        LoadingScreenBackgroundOverride: map[string,file] = {
            "FIVE_YEAR_ANNIVERSARY_TFT" = 0xaabbe8f3c789f59a
            "SET_REVIVAL_5_5_TFT" = 0x0c435abe800b8f08
            "SET_REVIVAL_TFT" = 0x92d011e39faadb4f
        }
    }
    0x88866617 = TFTStageData {
        mRounds: list[link] = { "Maps/Shipping/Map22/Rounds/TFT11_Round_Encounter_Carousel_Intro", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro1", "Maps/Shipping/Map22/Rounds/TFT14_Round_Intro2" }
    }
    0xcb623707 = 0x4527cab3 {
        groups: list2[embed] = {
            0x6b37502b {
                name: string = "Yasuo Yone"
                SpeciesIds: list2[u32] = { 38, 79 }
            }
        }
    }
    0x05009a47 = GameModeChampionList {
        mChampions: list2[hash] = { "Characters/TFTChampion" }
    }
    0x2c7e1b6f = MapCharacterList {
        Characters: list2[link] = { "Characters/PetPenguKnight", "Characters/PetGriffin", "Characters/PetGrumpyLion" }
    }
    0x365eee50 = MapCharacterList {
        Characters: list2[link] = { "Characters/PetPenguKnight", "Characters/PetGriffin", "Characters/PetGrumpyLion" }
    }
    0x3aac87ae = MapCharacterList {
        Characters: list2[link] = { "Characters/PetPenguKnight", "Characters/PetGriffin", "Characters/PetGrumpyLion" }
    }
    0xe340b68e = MapCharacterListContainer {}
    0x5ec67f3f = RespawnPointDataList {
        RespawnPoints: list[embed] = {
            RespawnPointData {
                Team: u32 = 100
                FirstSpawnPositionOffset: vec3 = { 160, 0, 120 }
            }
        }
    }
    0xa3c25554 = GameModeAutoItemPurchasingConfig {
        mMaxPurchaseAttemptsPerSession: i32 = 20
        mSequentiallyPurchasedRecItemBlockTypes: list[string] = { "starting", "early", "essential" }
        mRandomlyPurchasedRecItemBlockTypes: list[string] = { "offensive", "defensive", "protective" }
        mSituationalPurchasedRecItemBlockTypes: list[string] = { "situational" }
        mItemGroupToAvoidSellingAndSetCostCeiling: hash = "Items/ItemGroups/Boots"
    }
    0xa6506f8a = GameplayConfig {
        mAutoAttackMinPreCastLockoutDeltaTimeSec: f32 = 0.033
        mAutoAttackMinPostCastLockoutDeltaTimeSec: f32 = 0.033
        mLethalityPercentGivenAtLevel0: f32 = 1
        mLethalityScalesToLevel: i32 = 18
        mLethalityScalesCapsAtLevel: i32 = 30
        mLethalityRatioFromTarget: f32 = 0
        mLethalityRatioFromAttacker: f32 = 1
        AbilityHasteMax: f32 = 500
        mAdaptiveForceAbilityPowerScale: f32 = 1
        mAdaptiveForceAttackDamageScale: f32 = 0.6
        mMinionDeathDelay: f32 = 0.035
        mMinionAutoLeeway: f32 = 0.035
        mMinionAAHelperLimit: f32 = 190
        0x14a67d1e: f32 = 1
        mItemSellQueueTime: f32 = 0.25
        ExtendedVisibilityDuration: f32 = 1
        mCCScoreMultipliers: embed = CCScoreMultipliers {
            Stun: f32 = 1
            Taunt: f32 = 1
            Fear: f32 = 1
            flee: f32 = 1
            suppression: f32 = 1
            KnockUp: f32 = 1
            Knockback: f32 = 1
            polymorph: f32 = 1
            Root: f32 = 1
            silence: f32 = 1
            charm: f32 = 1
            Slow: f32 = 0.166
            blind: f32 = 0.5
            disarm: f32 = 0.5
            grounded: f32 = 0.5
            nearsight: f32 = 0.5
            drowsy: f32 = 0.166
            asleep: f32 = 1
        }
        mSummonerSpells: list[hash] = { "Shared/Spells/SummonerDot", "Shared/Spells/SummonerBarrier", "Shared/Spells/SummonerBoost" }
        mLegacySummonerSpells: list[hash] = { "Shared/Spells/SummonerMana" }
        mBasicAttackCalculation: pointer = GameCalculation {
            mSimpleTooltipCalculationDisplay: u8 = 5
            mExpandedTooltipCalculationDisplay: u8 = 5
            mFormulaParts: list[pointer] = {
                SubPartScaledProportionalToStat {
                    mSubpart: pointer = NamedDataValueCalculationPart {
                        mDataValue: hash = "PhysicalDamage"
                    }
                    mRatio: f32 = 1
                    mStat: u8 = 3
                    mStyleTag: string = "noScale"
                    mStyleTagIfScaled: string = "scaleAP"
                }
                SumOfSubPartsCalculationPart {
                    mSubparts: list[pointer] = {
                        StatByCoefficientCalculationPart {
                            mStat: u8 = 2
                            mCoefficient: f32 = 1
                        }
                        SubPartScaledProportionalToStat {
                            mSubpart: pointer = NamedDataValueCalculationPart {
                                mDataValue: hash = "PhysicalDamage"
                            }
                            mRatio: f32 = 1
                            mStat: u8 = 3
                            mStyleTag: string = "noScale"
                            mStyleTagIfScaled: string = "scaleAP"
                        }
                    }
                }
                StatByCoefficientCalculationPart {
                    mStat: u8 = 2
                    mCoefficient: f32 = 1
                }
            }
            mDisplayAsPercent: bool = true
        }
        mPerkRootSpellOrigination: hash = "Shared/Spells/SpellOriginPerk"
        mItemRootSpellOrigination: hash = "Shared/Spells/SpellOriginItem"
    }
    0xd5b1a6ea = LoadScreenTipConfiguration {
        mShowPBITipsOnLoadingScreen: bool = true
        mPBITipDurationOnLoadingScreen: f32 = 60
        mDurationInGame: f32 = 25
    }
    "Characters/TFT_TheLastDrop_Props" = Character {
        name: string = "TFT_TheLastDrop_Props"
    }
    "Characters/TFT10_AnimProp_StageBlob" = Character {
        name: string = "TFT_TheLastDrop_Props"
    }
    "Characters/TFT_Cyberpunk_Props" = Character {
        name: string = "TFT_TheLastDrop_Props"
    }
    "Characters/PetPoro" = Companion {
        FilepathHash: file = 0x4e7597987f654db6
        name: string = "PetPoro"
    }
    "Characters/PetMinion" = Companion {
        FilepathHash: file = 0x4e7597987f654db6
        name: string = "PetPoro"
    }
    "Characters/PetCupCake" = Companion {
        FilepathHash: file = 0x4e7597987f654db6
        name: string = "PetPoro"
    }
    0x3054f17a = TooltipFormat {
        mObjectName: string = "SpellTFT"
        mInputLocKeysWithDefaults: map[string,string] = {
            "keyName" = ""
            "keySummary" = ""
            "keyTooltip" = ""
        }
        mListNames: list[string] = { "LevelUp" }
        mListTypeChoices: map[string,string] = {
            "Cooldown" = "Spell_ListType_Cooldown"
            "Cost" = "Spell_ListType_Cost"
            "Effect%dAmount" = ""
        }
        mListStyles: map[u32,string] = {
            0 = "Spell_ListStyle_Default"
            1 = "Spell_ListType_Percent"
            2 = "Spell_ListStyle_Default"
        }
        mUsesListValues: bool = true
        mListValueSeparator: string = "Template_Spell_ValueSeparator"
        mListGridPrefix: string = "Template_Spell_GridPrefix"
        mListGridPostfix: string = "Template_Spell_GridPostfix"
        mListGridSeparator: string = "Template_Spell_GridSeparator"
        mOutputStrings: map[string,string] = {
            "Description" = "Template_Spell_Description"
            "DisplayName" = "Template_Spell_DisplayName"
            "Tooltip" = "Template_Spell_Tooltip"
        }
    }
    0xfffee0e7 = TooltipFormat {
        mObjectName: string = "SpellTFT"
        mInputLocKeysWithDefaults: map[string,string] = {
            "keyName" = ""
            "keySummary" = ""
            "keyTooltip" = ""
        }
        mListNames: list[string] = { "LevelUp" }
        mListTypeChoices: map[string,string] = {
            "Cooldown" = "Spell_ListType_Cooldown"
            "Cost" = "Spell_ListType_Cost"
            "Effect%dAmount" = ""
        }
        mListStyles: map[u32,string] = {
            0 = "Spell_ListStyle_Default"
            1 = "Spell_ListType_Percent"
            2 = "Spell_ListStyle_Default"
        }
        mUsesListValues: bool = true
        mListValueSeparator: string = "Template_Spell_ValueSeparator"
        mListGridPrefix: string = "Template_Spell_GridPrefix"
        mListGridPostfix: string = "Template_Spell_GridPostfix"
        mListGridSeparator: string = "Template_Spell_GridSeparator"
        mOutputStrings: map[string,string] = {
            "Description" = "Template_Spell_Description"
            "DisplayName" = "Template_Spell_DisplayName"
            "Tooltip" = "Template_Spell_Tooltip"
        }
    }
    0x29ae8a80 = GameMutatorExpansions {
        mExpandedMutator: string = "TFT_Set7_Stage2_Revival_CT"
        mMutators: list2[string] = { "AudioFeature(TFTSet15)", "TFTSetOverride(TFTSet7_Stage2_CT)", "TFT_RolesRevamped(1)" }
    }
    0x2b0d0db1 = GameMutatorExpansions {
        mExpandedMutator: string = "TFT_Set7_Stage2_Revival_CT"
        mMutators: list2[string] = { "AudioFeature(TFTSet15)", "TFTSetOverride(TFTSet7_Stage2_CT)", "TFT_RolesRevamped(1)" }
    }
    0x33cbbc55 = GameMutatorExpansions {
        mExpandedMutator: string = "TFT_Set7_Stage2_Revival_CT"
        mMutators: list2[string] = { "AudioFeature(TFTSet15)", "TFTSetOverride(TFTSet7_Stage2_CT)", "TFT_RolesRevamped(1)" }
    }
    0x2dddf158 = CharScript {
        ScriptName: string = "charscriptVisionWard_Jade"
        path: hash = 0x2dddf158
        sequences: map[hash,embed] = {
            0x6a7835b9 = RootScriptSequence {
                Blocks: list2[pointer] = {
                    0x00000000 {}
                }
            }
        }
    }
}
