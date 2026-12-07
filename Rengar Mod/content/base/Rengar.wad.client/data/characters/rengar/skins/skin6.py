#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {
    "data/characters/rengar/rengar.bin"
    "data/characters/rengar/animations/skin0.bin"
    "data/characters/rengar/old_headhunter.bin"
    "data/characters/rengar/old_allskins.bin"
}
entries: map[hash,embed] = {
    "Characters/Rengar/Skins/Skin6" = SkinCharacterDataProperties {
        skinClassification: u32 = 2
        championSkinId: i32 = 107006
        championSkinName: string = "RengarSkin06"
        skinParent: i32 = 1
        metaDataTags: string = "gender:male,race:vastaya,faction:ixtal,skinline:headhunter,appearance:feline"
        ChromaData: pointer = PresetChromaData {
            selectedPreset: u32 = 10
            rarityOverrides: map[string,u32] = {
                "riot" = 0
                "TENCENT" = 1
            }
        }
        loadscreen: embed = CensoredImage {
            image: file = "assets/repath/characters/rengar/skins/skin01/rengarloadscreen_1.tex"
        }
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = {
                "Rengar"
                "RengarSkin01"
                "Old"
                "OldHH"
            }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "Old_SFX"
                    bankPath: list[string] = {
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/old/old_sfx_audio.bnk"
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/old/old_sfx_events.bnk"
                    }
                    events: list[string] = {
                        "Play_sfx_OldHH_RengarEEmp_OH"
                        "Play_sfx_OldHH_RengarEEmp_OML"
                        "Play_sfx_RengarSkin01_RengarE_hit"
                        "Play_sfx_RengarSkin01_RengarE_missilelaunch"
                        "Play_sfx_RengarSkin01_RengarEEmpmis_OnHit"
                        "Play_sfx_RengarSkin01_RengarEEmpmis_OnMissileLaunch"
                        "Play_sfx_RengarSkin01_RengarPEmp_buffactivate"
                        "Play_sfx_RengarSkin01_RengarR_buffactivateheartbeat"
                        "Play_sfx_RengarSkin01_RengarR_buffactivateheartbeat_stop"
                        "Play_sfx_RengarSkin01_RengarR_OnBuffActivate"
                        "Play_sfx_RengarSkin01_RengarR_OnBuffDeactivate"
                        "Play_sfx_RengarSkin01_RengarR_OnCast"
                        "Play_sfx_RengarSkin01_RengarRSecondaryTarget_end"
                        "Play_sfx_RengarSkin01_RengarRSecondaryTarget_start"
                        "Play_sfx_RengarSkin01_RengarRstealth_end"
                        "Play_sfx_RengarSkin01_RengarRstealth_start"
                        "Stop_sfx_RengarSkin01_RengarR_buffactivateheartbeat"
                        "Stop_sfx_RengarSkin01_RengarR_OnBuffActivate"
                        "Stop_sfx_RengarSkin01_RengarR_OnBuffDeactivate"
                    }
                }
                BankUnit {
                    name: string = "Rengar_Skin01_SFX"
                    bankPath: list[string] = {
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/skin01/rengar_skin01_sfx_audio.bnk"
                        "assets/sounds/wwise2016/sfx/characters/rengar/skins/skin01/rengar_skin01_sfx_events.bnk"
                    }
                    events: list[string] = {
                        "Play_sfx_RengarSkin01_RengarE_hit"
                        "Play_sfx_RengarSkin01_RengarE_missilelaunch"
                        "Play_sfx_RengarSkin01_RengarEEmpmis_OnHit"
                        "Play_sfx_RengarSkin01_RengarEEmpmis_OnMissileLaunch"
                        "Play_sfx_RengarSkin01_RengarPEmp_buffactivate"
                        "Play_sfx_RengarSkin01_RengarR_buffactivateheartbeat"
                        "Play_sfx_RengarSkin01_RengarR_buffactivateheartbeat_stop"
                        "Play_sfx_RengarSkin01_RengarR_OnBuffActivate"
                        "Play_sfx_RengarSkin01_RengarR_OnBuffDeactivate"
                        "Play_sfx_RengarSkin01_RengarR_OnCast"
                        "Play_sfx_RengarSkin01_RengarRSecondaryTarget_end"
                        "Play_sfx_RengarSkin01_RengarRSecondaryTarget_start"
                        "Play_sfx_RengarSkin01_RengarRstealth_end"
                        "Play_sfx_RengarSkin01_RengarRstealth_start"
                        "Stop_sfx_RengarSkin01_RengarR_buffactivateheartbeat"
                        "Stop_sfx_RengarSkin01_RengarR_OnBuffActivate"
                        "Stop_sfx_RengarSkin01_RengarR_OnBuffDeactivate"
                    }
                }
                BankUnit {
                    name: string = "Rengar_Base_SFX"
                    bankPath: list[string] = {
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/base/rengar_base_sfx_audio.bnk"
                        "assets/sounds/wwise2016/sfx/characters/rengar/skins/base/rengar_base_sfx_events.bnk"
                    }
                }
                BankUnit {
                    name: string = "Rengar_Base_VO"
                    bankPath: list[string] = {
                        "assets/sounds/wwise2016/vo/en_us/characters/rengar/skins/base/rengar_base_vo_audio.bnk"
                        "assets/sounds/wwise2016/vo/en_us/characters/rengar/skins/base/rengar_base_vo_events.bnk"
                        "assets/sounds/wwise2016/vo/en_us/characters/rengar/skins/base/rengar_base_vo_audio.wpk"
                    }
                    events: list[string] = {
                        "Play_vo_Rengar_Attack2DGeneral"
                        "Play_vo_Rengar_Death3D"
                        "Play_vo_Rengar_FirstEncounter3DKhazix"
                        "Play_vo_Rengar_Joke3DGeneral"
                        "Play_vo_Rengar_Laugh3DGeneral"
                        "Play_vo_Rengar_Move2DStandard"
                        "Play_vo_Rengar_RengarBasicAttack2_cast3D"
                        "Play_vo_Rengar_RengarBasicAttack3_cast3D"
                        "Play_vo_Rengar_RengarBasicAttack_cast3D"
                        "Play_vo_Rengar_RengarCritAttack_cast3D"
                        "Play_vo_Rengar_RengarE_cast3D"
                        "Play_vo_Rengar_RengarEEmp_cast3D"
                        "Play_vo_Rengar_RengarQ_cast3D"
                        "Play_vo_Rengar_RengarQEmp_cast3D"
                        "Play_vo_Rengar_RengarR_cast3D"
                        "Play_vo_Rengar_RengarW_cast3D"
                        "Play_vo_Rengar_RengarWEmp_cast3D"
                        "Play_vo_Rengar_Spell3DPStackFive"
                        "Play_vo_Rengar_Spell3DPStackFour"
                        "Play_vo_Rengar_Spell3DPStackOne"
                        "Play_vo_Rengar_Spell3DPStackThree"
                        "Play_vo_Rengar_Spell3DPStackTwo"
                        "Play_vo_Rengar_Taunt3DGeneral"
                    }
                    voiceOver: bool = true
                }
            }
        }
        skinAnimationProperties: embed = skinAnimationProperties {
            animationGraphData: link = "Characters/Rengar/Animations/Skin0"
        }
        skinMeshProperties: embed = SkinMeshDataProperties {
            skeleton: string = "assets/repath/characters/rengar/skins/skin01/rengar_hunter.skl"
            simpleSkin: string = "assets/repath/characters/rengar/skins/skin01/rengar_hunter.skn"
            texture: file = "assets/repath/characters/rengar/skins/skin06/rengar_skin06_tx_cm.tex"
            skinScale: f32 = 0.9
            selfIllumination: f32 = 0.7
            overrideBoundingBox: option[vec3] = {
                { 180, 250, 180 }
            }
            reflectionFresnelColor: rgba = { 0, 0, 0, 255 }
            initialSubmeshToHide: string = "MinimalMesh"
        }
        armorMaterial: string = "Flesh"
        mContextualActionData: link = "Characters/Rengar/CAC/Rengar_Base"
        iconCircle: option[file] = {
            "assets/repath/characters/rengar/hud/rengar_circle_0.tex"
        }
        iconSquare: option[file] = {
            "assets/repath/characters/rengar/hud/rengar_square_0.tex"
        }
        iconAvatar: file = "assets/repath/characters/rengar/hud/rengar_circle_0.tex"
        healthBarData: embed = CharacterHealthBarDataRecord {
            unitHealthBarStyle: u8 = 12
        }
        mEmblems: list[embed] = {
            SkinEmblem {
                mEmblemData: link = "Emblems/29"
            }
        }
        mResourceResolver: link = "Characters/Rengar/Skins/Skin6/Resources"
        PersistentEffectConditions: list2[pointer] = {
            PersistentEffectConditionData {
                OwnerCondition: pointer = DelayedBoolMaterialDriver {
                    mBoolDriver: pointer = OneTrueMaterialDriver {
                        mDrivers: list[pointer] = {
                            HasBuffDynamicMaterialBoolDriver {
                                Spell: hash = "Characters/Rengar/Spells/RengarRAbility/RengarR"
                            }
                            HasBuffDynamicMaterialBoolDriver {
                                mScriptName: string = "RengarR"
                            }
                        }
                    }
                    mDelayOn: f32 = 2.06
                }
                SubmeshesToShow: list2[hash] = {
                    "MinimalMesh"
                }
            }
            PersistentEffectConditionData {
                OwnerCondition: pointer = AllTrueMaterialDriver {
                    mDrivers: list[pointer] = {
                        IsAnimationPlayingDynamicMaterialBoolDriver {
                            mAnimationNames: list[hash] = {
                                "Body_Visibility"
                            }
                        }
                        NotMaterialDriver {
                            mDriver: pointer = IsInGrassDynamicMaterialBoolDriver {}
                        }
                    }
                }
                PersistentVfxs: list2[embed] = {
                    PersistentVfxData {
                        effectKey: hash = "Rengar_R_LeapMat"
                    }
                }
            }
        }
        0x55d3758e: string = "assets/repath/characters/rengar/skins/skin06/chromapreview.tex"
        objectPath: hash = "Characters/Rengar/Skins/Skin6"
    }
    "Characters/Rengar/Skins/Skin6/Particles/Rengar_Skin6_R_LeapMat" = VfxSystemDefinitionData {
        complexEmitterDefinitionData: list[pointer] = {
            VfxEmitterDefinitionData {
                rate: embed = ValueFloat {
                    constantValue: f32 = 1
                }
                particleLifetime: embed = ValueFloat {
                    constantValue: f32 = 1
                }
                isSingleParticle: flag = true
                emitterName: string = "Leap6"
                bindWeight: embed = ValueFloat {
                    constantValue: f32 = 1
                }
                primitive: pointer = VfxPrimitiveAttachedMesh {}
                Color: embed = ValueColor {
                    dynamics: pointer = VfxAnimatedColorVariableData {
                        times: list[f32] = {
                            0
                            0.3
                            1
                        }
                        values: list[vec4] = {
                            { 1, 1, 1, 1 }
                            { 1, 1, 1, 1 }
                            { 1, 1, 1, 0 }
                        }
                    }
                }
                pass: i16 = -2001
                meshRenderFlags: u8 = 0
                blendMode: u8 = 1
                depthBiasFactors: vec2 = { -1, -4 }
                particleIsLocalOrientation: flag = true
                isUniformScale: flag = true
                texture: string = "assets/repath/characters/rengar/skins/skin06/rengar_skin06_tx_cm.tex"
            }
        }
        particleName: string = "Rengar_Skin6_R_LeapMat"
        particlePath: string = "Characters/Rengar/Skins/Skin6/Particles/Rengar_Skin6_R_LeapMat"
        0x9836cd87: u8 = 1
        objectPath: hash = "Characters/Rengar/Skins/Skin6/Particles/Rengar_Skin6_R_LeapMat"
    }
    "Characters/Rengar/Skins/Skin6/Resources" = ResourceResolver {
        resourceMap: map[hash,link] = {
            "Rengar_BA1_Cas" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_BA1_Cas"
            "Rengar_BA2_Cas" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_BA2_Cas"
            "Rengar_BA3_Cas" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_BA3_Cas"
            "Rengar_BA_tar_01" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA_tar_01"
            "Rengar_BA_tar_crit_01" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA_tar_crit_01"
            "Rengar_C_Cas" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_C_Cas"
            "Rengar_E_Max_Mis" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_E_Max_Mis"
            "Rengar_E_Max_Tar" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_E_Max_Tar"
            "Rengar_E_Mis" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_E_Mis"
            "Rengar_E_Tar" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_E_Tar"
            "Rengar_P_Buf_Dash_01" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_P_Buf_Enhanced_Ring" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_P_Buf_Enhanced_Ring"
            "Rengar_P_Leap_Grass" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_P_Leap_Grass"
            "Rengar_P_Leap_tar_crit_sound" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_P_Leap_tar_sound" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_AS_Buf" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Buf_Blade" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Buf_Blade"
            "Rengar_Q_Buf_Blade_Max" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Buf_Blade"
            "Rengar_Q_Buf_Claw" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Buf_Claw"
            "Rengar_Q_Buf_Claw_Max" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Buf_Claw"
            "Rengar_Q_Cas" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Cas_Max" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Max_Tar" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Max_Tar"
            "Rengar_Q_Strike" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Tar" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Tar"
            "Rengar_R_Armor_shred_tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Armor_shred_tar"
            "Rengar_R_Buf" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_R_Buf"
            "Rengar_R_Primary_Target" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Primary_Target"
            "Rengar_R_Primary_Target_Enhanced" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_R_Primary_Target_Enhanced"
            "Rengar_R_Secondary_Target" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_R_Secondary_Target_Sound_Off" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Secondary_Target_Sound_Off"
            "Rengar_R_Secondary_Target_Sound_On" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Secondary_Target_Sound_On"
            "Rengar_W_Emp_Buf2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Heal"
            "Rengar_W_Heal" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_W_Max_Buf" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_W_Max_Roar" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_W_Max_Roar"
            "Rengar_W_Max_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Max_Tar"
            "Rengar_W_Roar" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_W_Roar"
            "Rengar_W_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Tar"
            "rengar_emote_dance_sound_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "rengar_emote_death_sound_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "rengar_emote_joke_sound_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "rengar_emote_laugh_sound_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "rengar_emote_taunt_sound_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_LeapSound_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_LeapSound"
            "Rengar_VO_Seen_BV2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_P_Buf_Max" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_P_Buf_Max_New"
            "Rengar_R_Screen_Overlay_Target" = "Characters/Rengar/Skins/Skin0/TextureResources/Rengar_Base_R_screen_overlay_target"
            "Rengar_Q_Cas2" = "Characters/Rengar/Skins/Skin1/Particles/Rengar_Skin01_Q_Cas2"
            "Rengar_Q_Tar_Visuals" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Tar_Visuals"
            "Rengar_R_LeapMat" = "Characters/Rengar/Skins/Skin6/Particles/Rengar_Skin6_R_LeapMat"
        }
    }
}
