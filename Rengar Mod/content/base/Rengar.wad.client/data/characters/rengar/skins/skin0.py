#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {
    "data/characters/rengar/rengar.bin"
    "data/characters/rengar/animations/skin0.bin"
    "data/characters/rengar/old_base_ssw.bin"
    "data/characters/rengar/old_allskins.bin"
}
entries: map[hash,embed] = {
    "Characters/Rengar/Skins/Skin0" = SkinCharacterDataProperties {
        skinClassification: u32 = 1
        championSkinId: i32 = 107000
        championSkinName: string = "Rengar"
        metaDataTags: string = "gender:male,race:vastaya,faction:ixtal,appearance:feline"
        loadscreen: embed = CensoredImage {
            image: file = "assets/repath/characters/rengar/skins/base/rengarloadscreen.tex"
        }
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = {
                "Rengar"
                "Old"
            }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "Old_SFX"
                    bankPath: list[string] = {
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/old/old_sfx_audio.bnk"
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/old/old_sfx_events.bnk"
                    }
                    events: list[string] = {
                        "Play_sfx_Old_RengarE_OH"
                        "Play_sfx_Old_RengarE_OML"
                        "Play_sfx_Old_RengarEEmp_OH"
                        "Play_sfx_Old_RengarEEmp_OML"
                        "Play_sfx_Old_RengarP_Leap_Grass"
                        "Play_sfx_Old_RengarP_MaxFerocity"
                        "Play_sfx_Old_RengarQ_Stab"
                        "Play_sfx_Old_RengarQEmp_Stab"
                        "Play_sfx_OldHH_RengarEEmp_OH"
                        "Play_sfx_OldHH_RengarEEmp_OML"
                        "Play_sfx_Rengar_RengarBasicAttack2_OnCast"
                        "Play_sfx_Rengar_RengarBasicAttack2_OnHit"
                        "Play_sfx_Rengar_RengarBasicAttack3_OnCast"
                        "Play_sfx_Rengar_RengarBasicAttack3_OnHit"
                        "Play_sfx_Rengar_RengarBasicAttack_OnCast"
                        "Play_sfx_Rengar_RengarBasicAttack_OnHit"
                        "Play_sfx_Rengar_RengarCritAttack_OnCast"
                        "Play_sfx_Rengar_RengarCritAttack_OnHit"
                        "Play_sfx_Rengar_RengarE_hit"
                        "Play_sfx_Rengar_RengarE_missilelaunch"
                        "Play_sfx_Rengar_RengarE_OnCast"
                        "Play_sfx_Rengar_RengarEEmp_OnCast"
                        "Play_sfx_Rengar_RengarEEmpmis_OnHit"
                        "Play_sfx_Rengar_RengarEEmpmis_OnMissileLaunch"
                        "Play_sfx_Rengar_RengarP_cast"
                        "Play_sfx_Rengar_RengarP_leaphit"
                        "Play_sfx_Rengar_RengarPEmp_buffactivate"
                        "Play_sfx_Rengar_RengarQ_buffactivate"
                        "Play_sfx_Rengar_RengarQ_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarQ_OnCast"
                        "Play_sfx_Rengar_RengarQAttack_OnCast"
                        "Play_sfx_Rengar_RengarQAttack_OnHit"
                        "Play_sfx_Rengar_RengarQEmp_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarQEmp_OnCast"
                        "Play_sfx_Rengar_RengarQEmpAttack_OnCast"
                        "Play_sfx_Rengar_RengarQEmpAttack_OnHit"
                        "Play_sfx_Rengar_RengarR_buffactivateheartbeat"
                        "Play_sfx_Rengar_RengarR_buffactivateheartbeat_stop"
                        "Play_sfx_Rengar_RengarR_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarR_OnCast"
                        "Play_sfx_Rengar_RengarRpassivebuff_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarRSecondaryTarget_end"
                        "Play_sfx_Rengar_RengarRSecondaryTarget_start"
                        "Play_sfx_Rengar_RengarRstealth_end"
                        "Play_sfx_Rengar_RengarRstealth_start"
                        "Play_sfx_Rengar_RengarW_OnCast"
                        "Play_sfx_Rengar_RengarWBuff_buffactivate"
                        "Play_sfx_Rengar_RengarWEmp_OnCast"
                        "Play_sfx_Rengar_Taunt3D_buffactivate"
                        "Stop_sfx_Rengar_RengarQ_buffactivate"
                    }
                }
                BankUnit {
                    name: string = "Rengar_Base_SFX"
                    bankPath: list[string] = {
                        "assets/repath/sounds/wwise2016/sfx/characters/rengar/skins/base/rengar_base_sfx_audio.bnk"
                        "assets/sounds/wwise2016/sfx/characters/rengar/skins/base/rengar_base_sfx_events.bnk"
                    }
                    events: list[string] = {
                        "Play_sfx_Rengar_Dance3D_buffactivate"
                        "Play_sfx_Rengar_Death3D_cast"
                        "Play_sfx_Rengar_Joke3D_buffactivate"
                        "Play_sfx_Rengar_Laugh3D_buffactivate"
                        "Play_sfx_Rengar_RengarBasicAttack2_OnCast"
                        "Play_sfx_Rengar_RengarBasicAttack2_OnHit"
                        "Play_sfx_Rengar_RengarBasicAttack3_OnCast"
                        "Play_sfx_Rengar_RengarBasicAttack3_OnHit"
                        "Play_sfx_Rengar_RengarBasicAttack_OnCast"
                        "Play_sfx_Rengar_RengarBasicAttack_OnHit"
                        "Play_sfx_Rengar_RengarCritAttack_OnCast"
                        "Play_sfx_Rengar_RengarCritAttack_OnHit"
                        "Play_sfx_Rengar_RengarE_hit"
                        "Play_sfx_Rengar_RengarE_missilelaunch"
                        "Play_sfx_Rengar_RengarE_OnCast"
                        "Play_sfx_Rengar_RengarEEmp_OnCast"
                        "Play_sfx_Rengar_RengarEEmpmis_OnHit"
                        "Play_sfx_Rengar_RengarEEmpmis_OnMissileLaunch"
                        "Play_sfx_Rengar_RengarP_cast"
                        "Play_sfx_Rengar_RengarP_leaphit"
                        "Play_sfx_Rengar_RengarPEmp_buffactivate"
                        "Play_sfx_Rengar_RengarQ_buffactivate"
                        "Play_sfx_Rengar_RengarQ_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarQ_OnCast"
                        "Play_sfx_Rengar_RengarQAttack_OnCast"
                        "Play_sfx_Rengar_RengarQAttack_OnHit"
                        "Play_sfx_Rengar_RengarQEmp_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarQEmp_OnCast"
                        "Play_sfx_Rengar_RengarQEmpAttack_OnCast"
                        "Play_sfx_Rengar_RengarQEmpAttack_OnHit"
                        "Play_sfx_Rengar_RengarR_buffactivateheartbeat"
                        "Play_sfx_Rengar_RengarR_buffactivateheartbeat_stop"
                        "Play_sfx_Rengar_RengarR_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarR_OnCast"
                        "Play_sfx_Rengar_RengarRpassivebuff_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarRSecondaryTarget_end"
                        "Play_sfx_Rengar_RengarRSecondaryTarget_start"
                        "Play_sfx_Rengar_RengarRstealth_end"
                        "Play_sfx_Rengar_RengarRstealth_start"
                        "Play_sfx_Rengar_RengarW_OnCast"
                        "Play_sfx_Rengar_RengarWBuff_buffactivate"
                        "Play_sfx_Rengar_RengarWEmp_OnCast"
                        "Play_sfx_Rengar_Taunt3D_buffactivate"
                        "Stop_sfx_Rengar_RengarQ_buffactivate"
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
            skeleton: string = "assets/repath/characters/rengar/skins/base/rengar_base.skl"
            simpleSkin: string = "assets/repath/characters/rengar/skins/base/rengar_base.skn"
            texture: file = "assets/repath/characters/rengar/skins/base/rengar_base_tx_cm.tex"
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
        healthBarData: embed = CharacterHealthBarDataRecord {
            unitHealthBarStyle: u8 = 12
        }
        mResourceResolver: link = "Characters/Rengar/Skins/Skin0/Resources"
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
        objectPath: hash = "Characters/Rengar/Skins/Skin0"
    }
    "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_LeapMat" = VfxSystemDefinitionData {
        complexEmitterDefinitionData: list[pointer] = {
            VfxEmitterDefinitionData {
                rate: embed = ValueFloat {
                    constantValue: f32 = 1
                }
                particleLifetime: embed = ValueFloat {
                    constantValue: f32 = 1
                }
                isSingleParticle: flag = true
                emitterName: string = "Leap0"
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
                texture: string = "assets/repath/characters/rengar/skins/base/rengar_base_tx_cm.tex"
            }
        }
        particleName: string = "Rengar_Base_R_LeapMat"
        particlePath: string = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_LeapMat"
        0x9836cd87: u8 = 1
        objectPath: hash = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_LeapMat"
    }
    "Characters/Rengar/Skins/Skin0/Resources" = ResourceResolver {
        resourceMap: map[hash,link] = {
            "Rengar_BA1_Cas" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA1_Cas"
            "Rengar_BA2_Cas" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA2_Cas"
            "Rengar_BA3_Cas" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA3_Cas"
            "Rengar_BA_tar_01" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA_tar_01"
            "Rengar_BA_tar_crit_01" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_BA_tar_crit_01"
            "Rengar_C_Cas" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_C_Cas"
            "Rengar_E_Max_Mis" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_E_Max_Mis"
            "Rengar_E_Max_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_E_Max_Tar"
            "Rengar_E_Mis" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_E_Mis"
            "Rengar_E_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_E_Tar"
            "Rengar_P_Buf_Dash_01" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_P_Buf_Enhanced_Ring" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_P_Buf_Enhanced_Ring"
            "Rengar_P_Leap_Grass" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_P_Leap_Grass"
            "Rengar_P_Leap_tar_crit_sound" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_P_Leap_tar_sound" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_AS_Buf" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Buf_Blade" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Buf_Blade"
            "Rengar_Q_Buf_Blade_Max" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Buf_Blade"
            "Rengar_Q_Buf_Claw" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Buf_Claw"
            "Rengar_Q_Buf_Claw_Max" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Buf_Claw"
            "Rengar_Q_Cas" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Cas_Max" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Max_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Max_Tar"
            "Rengar_Q_Strike" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_Q_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Tar"
            "Rengar_R_Armor_shred_tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Armor_shred_tar"
            "Rengar_R_Buf" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Buf"
            "Rengar_R_Primary_Target" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Primary_Target"
            "Rengar_R_Primary_Target_Enhanced" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Primary_Target_Enhanced"
            "Rengar_R_Secondary_Target" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_R_Secondary_Target_Sound_Off" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Secondary_Target_Sound_Off"
            "Rengar_R_Secondary_Target_Sound_On" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_Secondary_Target_Sound_On"
            "Rengar_W_Emp_Buf2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Heal"
            "Rengar_W_Heal" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_W_Max_Buf" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_EmptyVFX"
            "Rengar_W_Max_Roar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Max_Roar"
            "Rengar_W_Max_Tar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Max_Tar"
            "Rengar_W_Roar" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_W_Roar"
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
            "Rengar_Q_Cas2" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Cas2"
            "Rengar_Q_Tar_Visuals" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_Q_Tar_Visuals"
            "Rengar_R_LeapMat" = "Characters/Rengar/Skins/Skin0/Particles/Rengar_Base_R_LeapMat"
        }
    }
}
