#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {}
entries: map[hash,embed] = {
    "Characters/Rengar/Animations/Skin2" = animationGraphData {
        mCascadeBlendValue: f32 = 0
        mClipDataMap: map[hash,pointer] = {
            "Channel" = ParallelClipData {
                mFlags: u32 = 2
                mClipNameList: list[hash] = {
                    "ArenaGateFix"
                    "Channel_Actions"
                    "Channel_Channel"
                    "ArenaAugmentFix"
                }
            }
            "ArenaGateFix" = AtomicClipData {
                mTrackDataName: hash = "Channel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_channel.anm"
                }
            }
            "ArenaAugmentFix" = AtomicClipData {
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_channel.anm"
                }
            }
            "Channel_Channel" = AtomicClipData {
                mTrackDataName: hash = "Channel"
                mEventDataMap: map[hash,pointer] = {
                    "Channel_Actions" = StopAnimationEventData {
                        mStopAnimationName: hash = "Channel_Actions"
                        mStartFrame: f32 = 1
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_channel.anm"
                }
            }
            "Channel_Actions" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_channel.anm"
                }
            }
            "Channel_Wndup" = AtomicClipData {
                mFlags: u32 = 2
                mTrackDataName: hash = "Channel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_channel_wndpup.anm"
                }
            }
            "Crit" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Crit_Base"
                    "Crit_Null"
                }
            }
            "Crit_Base" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mEventDataMap: map[hash,pointer] = {
                    "Crit" = ParticleEventData {
                        mStartFrame: f32 = 3
                        mEffectKey: hash = "Rengar_C_Cas"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {}
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_crit.anm"
                }
            }
            "Crit_Null" = AtomicClipData {
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Null"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_crit.anm"
                }
            }
            "Dance_Base" = AtomicClipData {
                mFlags: u32 = 2
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Audio_Dance" = SoundEventData {
                        mSoundName: string = "Play_sfx_Rengar_Dance3D_buffactivate"
                    }
                    "Spell2" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell2"
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_dance.anm"
                }
            }
            "death" = AtomicClipData {
                mTrackDataName: hash = "Recall"
                mEventDataMap: map[hash,pointer] = {
                    "Channel" = StopAnimationEventData {
                        mStopAnimationName: hash = "Channel"
                    }
                    "Channel_Wndup" = StopAnimationEventData {
                        mStopAnimationName: hash = "Channel_Wndup"
                    }
                    "Audio_Death" = SoundEventData {
                        mSoundName: string = "Play_sfx_Rengar_Death3D_cast"
                        mIsLoop: bool = false
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_death.anm"
                }
            }
            "Idle1_Base" = AtomicClipData {
                mFlags: u32 = 3
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle1.anm"
                }
            }
            "Idle2_Base" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle2.anm"
                }
            }
            "Laugh_BASE" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Audio_Laugh" = SoundEventData {
                        mSoundName: string = "Play_sfx_Rengar_Laugh3D_buffactivate"
                        mIsLoop: bool = false
                    }
                    "Spell2" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell2"
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_laugh.anm"
                }
            }
            "Run" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                        mAnimationNames: list[hash] = {
                            "Spell5_BASE"
                            "Spell5_Null"
                        }
                    }
                }
                mChangeAnimationMidPlay: bool = true
                mTrueConditionClipName: hash = "Run_Leap"
                mFalseConditionClipName: hash = "Run_NoLeap"
            }
            "Run_Leap" = AtomicClipData {
                mFlags: u32 = 2
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Spell3" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell3_Idle"
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_run1.anm"
                }
            }
            "Run_NoLeap" = AtomicClipData {
                mFlags: u32 = 2
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_run1.anm"
                }
            }
            "Run2" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = SubmeshVisibilityBoolDriver {
                        Submeshes: list[hash] = {
                            "MinimalMesh"
                        }
                    }
                }
                mChangeAnimationMidPlay: bool = true
                mPlayAnimChangeFromBeginning: bool = true
                mTrueConditionClipName: hash = "Run2_BASE"
                mFalseConditionClipName: hash = "Run1_Fast"
            }
            "Run2_BASE" = AtomicClipData {
                mFlags: u32 = 2
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_run2.anm"
                }
            }
            "Spell2" = AtomicClipData {
                mMaskDataName: hash = "UpperBody"
                mTrackDataName: hash = "Spell"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_spell2.anm"
                }
            }
            "Spell3" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = AllTrueMaterialDriver {
                        mDrivers: list[pointer] = {
                            IsAnimationPlayingDynamicMaterialBoolDriver {
                                mAnimationNames: list[hash] = {
                                    "Spell5_BASE"
                                    "Spell5_Null"
                                }
                            }
                            FloatComparisonMaterialDriver {
                                mOperator: u32 = 3
                                mValueA: pointer = AnimationFractionDynamicMaterialFloatDriver {
                                    mAnimationName: hash = "Spell5_Null"
                                }
                                mValueB: pointer = FloatLiteralMaterialDriver {
                                    mValue: f32 = 0.18
                                }
                            }
                        }
                    }
                }
                mTrueConditionClipName: hash = "Spell3_Midair"
                mFalseConditionClipName: hash = "Spell3_Check"
            }
            "Spell3_Check" = ConditionBoolClipData {
                Updater: pointer = IsMovingParametricUpdater {}
                mChangeAnimationMidPlay: bool = true
                mTrueConditionClipName: hash = "Spell3_Run"
                mFalseConditionClipName: hash = "Spell3_Idle"
            }
            "Spell3_Midair" = AtomicClipData {
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Stop"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_spell3.anm"
                }
            }
            "Spell3_Run" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_spell3.anm"
                }
            }
            "Spell3_Idle" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_spell3.anm"
                }
            }
            "Spell5" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = OneTrueMaterialDriver {
                        mDrivers: list[pointer] = {
                            HasBuffDynamicMaterialBoolDriver {
                                Spell: hash = "Characters/Rengar/Spells/RengarRAbility/RengarR"
                            }
                            HasBuffDynamicMaterialBoolDriver {
                                mScriptName: string = "RengarR"
                            }
                        }
                    }
                }
                mTrueConditionClipName: hash = "Spell5_Ult"
                mFalseConditionClipName: hash = "Spell5_Bush"
            }
            "Spell5_Bush" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Spell5_Null"
                    "Spell5_BASE"
                }
            }
            "Spell5_Ult" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Spell5_Null"
                    "Spell5_BASE"
                    "Body_Visibility"
                }
            }
            "Spell5_BASE" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Actions"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_dash1.anm"
                }
            }
            "Spell5_Null" = AtomicClipData {
                mFlags: u32 = 1
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Null"
                mEventDataMap: map[hash,pointer] = {
                    "Spell3" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell3"
                        mEndFrame: f32 = 24
                    }
                    "StopTurn" = LockRootOrientationEventData {
                        JointName: hash = "root"
                        mEndFrame: f32 = 20
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_dash1.anm"
                }
            }
            "Body_Visibility" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "BodyVisibility"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_laugh.anm"
                }
            }
            "Attack4" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Attack4_Actions"
                    "Tiamat_Logic_On"
                }
            }
            "Attack4_Actions" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mTickDuration: f32 = 0.034
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack4.anm"
                }
            }
            "Tiamat_Logic_On" = AtomicClipData {
                mFlags: u32 = 6
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Null"
                mEventDataMap: map[hash,pointer] = {
                    "Q" = ParticleEventData {
                        mStartFrame: f32 = 4
                        mEffectKey: hash = "Rengar_Q_Cas2"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {}
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                    }
                }
                mTickDuration: f32 = 0.034
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack4.anm"
                }
            }
            "Taunt_Base" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Audio_Taunt" = SoundEventData {
                        mSoundName: string = "Play_sfx_Rengar_Taunt3D_buffactivate"
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_taunt.anm"
                }
            }
            "Attack1" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = IsAttackingBoolDriver {}
                }
                mTrueConditionClipName: hash = "Attack1_BASE"
                mFalseConditionClipName: hash = "Tiamat_Override"
            }
            "Tiamat_Override" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = OneTrueMaterialDriver {
                        mDrivers: list[pointer] = {
                            HasBuffDynamicMaterialBoolDriver {
                                Spell: hash = "Characters/Rengar/Spells/RengarQAbility/RengarQ"
                            }
                            HasBuffDynamicMaterialBoolDriver {
                                Spell: hash = "Characters/Rengar/Spells/RengarQAbility/RengarQEmp"
                            }
                            HasBuffDynamicMaterialBoolDriver {
                                mScriptName: string = "RengarQ"
                            }
                            HasBuffDynamicMaterialBoolDriver {
                                mScriptName: string = "RengarQEmp"
                            }
                        }
                    }
                }
                mTrueConditionClipName: hash = "Attack4"
                mFalseConditionClipName: hash = "Tiamat_StateCheck"
            }
            "Tiamat_StateCheck" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                        mAnimationNames: list[hash] = {
                            "Tiamat_Logic_On"
                        }
                    }
                }
                mTrueConditionClipName: hash = "Attack4"
                mFalseConditionClipName: hash = "Attack1_BASE"
            }
            "Attack1_BASE" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Attack1_Actions"
                    "Attack1_Null"
                }
            }
            "Attack1_Actions" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mEventDataMap: map[hash,pointer] = {
                    "BA1" = ParticleEventData {
                        mStartFrame: f32 = 2
                        mEffectKey: hash = "Rengar_BA1_Cas"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {}
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack1.anm"
                }
            }
            "Attack1_Null" = AtomicClipData {
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Null"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack1.anm"
                }
            }
            "Attack2" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Attack2_BASE"
                    "Attack2_Null"
                }
            }
            "Attack2_BASE" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mEventDataMap: map[hash,pointer] = {
                    "BA2" = ParticleEventData {
                        mStartFrame: f32 = 2
                        mEffectKey: hash = "Rengar_BA2_Cas"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {}
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack2.anm"
                }
            }
            "Attack2_Null" = AtomicClipData {
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Null"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack2.anm"
                }
            }
            "Attack3" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Attack3_BASE"
                    "Attack3_Null"
                }
            }
            "Attack3_BASE" = AtomicClipData {
                mTrackDataName: hash = "Actions"
                mEventDataMap: map[hash,pointer] = {
                    "BA3" = ParticleEventData {
                        mStartFrame: f32 = 2
                        mEffectKey: hash = "Rengar_BA3_Cas"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {}
                        }
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack3.anm"
                }
            }
            "Attack3_Null" = AtomicClipData {
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Null"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_attack3.anm"
                }
            }
            "Joke" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Audio_Joke" = SoundEventData {
                        mSoundName: string = "Play_sfx_Rengar_Joke3D_buffactivate"
                        mIsLoop: bool = false
                    }
                    "Spell2" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell2"
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_joke.anm"
                }
            }
            "Idle3_BASE" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle3.anm"
                }
            }
            "Run1_Fast_BASE" = AtomicClipData {
                mFlags: u32 = 3
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_run1_fast.anm"
                }
            }
            "Run1_Fast_Leap" = AtomicClipData {
                mFlags: u32 = 3
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Spell3" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell3_Idle"
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_run1_fast.anm"
                }
            }
            "Recall" = AtomicClipData {
                mTrackDataName: hash = "Recall"
                mEventDataMap: map[hash,pointer] = {
                    "Hood" = SubmeshVisibilityEventData {
                        mStartFrame: f32 = 67
                        mShowSubmeshList: list[hash] = {
                            "Hood"
                        }
                    }
                    "Audio_Recall" = SoundEventData {
                        mSoundName: string = "Play_sfx_Rengar_Recall3D_buffactivate"
                        mIsLoop: bool = false
                    }
                    "Attack1_BASE" = StopAnimationEventData {
                        mStopAnimationName: hash = "Attack1_BASE"
                        mEndFrame: f32 = 2
                    }
                    "Attack2" = StopAnimationEventData {
                        mStopAnimationName: hash = "Attack2"
                        mEndFrame: f32 = 2
                    }
                    "Attack3" = StopAnimationEventData {
                        mStopAnimationName: hash = "Attack3"
                        mEndFrame: f32 = 2
                    }
                    "Attack4_Actions" = StopAnimationEventData {
                        mStopAnimationName: hash = "Attack4_Actions"
                        mEndFrame: f32 = 2
                    }
                    "Crit" = StopAnimationEventData {
                        mStopAnimationName: hash = "Crit"
                        mEndFrame: f32 = 2
                    }
                    "Spell5_BASE" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell5_BASE"
                        mEndFrame: f32 = 2
                    }
                    "Spell5_Null" = StopAnimationEventData {
                        mStopAnimationName: hash = "Spell5_Null"
                        mEndFrame: f32 = 2
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_recall.anm"
                }
            }
            "Run1_Fast" = ConditionBoolClipData {
                Updater: pointer = LogicDriverBoolParametricUpdater {
                    driver: pointer = IsAnimationPlayingDynamicMaterialBoolDriver {
                        mAnimationNames: list[hash] = {
                            "Spell5_BASE"
                            "Spell5_Null"
                        }
                    }
                }
                mChangeAnimationMidPlay: bool = true
                mTrueConditionClipName: hash = "Run1_Fast_PAR2"
                mFalseConditionClipName: hash = "Run1_Fast_PAR"
            }
            "Run1_Fast_PAR" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Run1_Fast_TASSEL"
                    "Run1_Fast_BASE"
                }
            }
            "Run1_Fast_PAR2" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Run1_Fast_TASSEL"
                    "Run1_Fast_Leap"
                }
            }
            "Run1_Fast_TASSEL" = AtomicClipData {
                mFlags: u32 = 6
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_run1_fast.anm"
                }
            }
            "Idle1_TASSEL" = AtomicClipData {
                mFlags: u32 = 6
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_idle1.anm"
                }
            }
            "Idle2_TASSEL" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_idle2.anm"
                }
            }
            "Idle3_TASSEL" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_idle3.anm"
                }
            }
            "Taunt_TASSEL" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_taunt.anm"
                }
            }
            "taunt" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Taunt_Base"
                    "Taunt_TASSEL"
                }
            }
            "Laugh_TASSEL" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_laugh.anm"
                }
            }
            "Laugh" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Laugh_BASE"
                    "Laugh_TASSEL"
                }
            }
            "Dance" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Dance_Base"
                    "Dance_TASSEL"
                }
            }
            "Dance_TASSEL" = AtomicClipData {
                mFlags: u32 = 6
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_dance.anm"
                }
            }
            "Recall_Winddown" = AtomicClipData {
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    "Winddown" = SubmeshVisibilityEventData {
                        mEndFrame: f32 = 2
                        mShowSubmeshList: list[hash] = {
                            "Hood"
                        }
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle1.anm"
                }
            }
            "Hood_Loop" = AtomicClipData {
                mFlags: u32 = 2
                mMaskDataName: hash = "Hood"
                mTrackDataName: hash = "Hood"
                mEventDataMap: map[hash,pointer] = {
                    "HoodLoop" = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = {
                            "Hood"
                        }
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_hood_loop.anm"
                }
            }
            "Hood_Off" = AtomicClipData {
                mMaskDataName: hash = "Arm"
                mTrackDataName: hash = "Hood"
                mEventDataMap: map[hash,pointer] = {
                    "hoodoff" = SubmeshVisibilityEventData {
                        mEndFrame: f32 = 17
                        mShowSubmeshList: list[hash] = {
                            "Hood"
                        }
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_hood_off.anm"
                }
            }
            "Hood_On_BASE" = AtomicClipData {
                mFlags: u32 = 8
                mMaskDataName: hash = "Arm"
                mTrackDataName: hash = "Hood"
                mEventDataMap: map[hash,pointer] = {
                    "hoodon" = SubmeshVisibilityEventData {
                        mStartFrame: f32 = 14
                        mShowSubmeshList: list[hash] = {
                            "Hood"
                        }
                    }
                }
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_hood_on.anm"
                }
            }
            "Hood_On" = SequencerClipData {
                mClipNameList: list[hash] = {
                    "Hood_On_BASE"
                    "Hood_Loop"
                }
            }
            "Idle1" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Idle1_Base"
                    "Idle1_TASSEL"
                    "Idle1_PAR"
                }
            }
            "Idle2" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Idle2_Base"
                    "Idle2_TASSEL"
                }
            }
            "Idle3" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Idle3_TASSEL"
                    "Idle3_BASE"
                }
            }
            "Idle1_PAR" = SequencerClipData {
                mFlags: u32 = 6
                mClipNameList: list[hash] = {
                    "Khazix_Ongoing"
                }
            }
            "Khazix_Ongoing" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "empty"
                mTrackDataName: hash = "Loop"
                mTickDuration: f32 = 0.006
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle1.anm"
                }
            }
            "Spawn" = SelectorClipData {
                mSelectorPairDataList: list[embed] = {
                    SelectorPairData {
                        mClipName: hash = "Idle_Var01"
                        mProbability: f32 = 50
                    }
                    SelectorPairData {
                        mClipName: hash = "Idle2_PAR"
                        mProbability: f32 = 25
                    }
                    SelectorPairData {
                        mClipName: hash = "Idle3_PAR"
                        mProbability: f32 = 25
                    }
                }
            }
            "Idle_Var01" = AtomicClipData {
                mTrackDataName: hash = "BodyVisibility"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle1.anm"
                }
                startFrame: f32 = 60
            }
            "Idle2_PAR" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Idle_Var02"
                    "Idle_Alt2"
                }
            }
            "Idle3_PAR" = ParallelClipData {
                mClipNameList: list[hash] = {
                    "Idle_Alt3"
                    "Idle_Var03"
                }
            }
            "Idle_Var02" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle2.anm"
                }
                startFrame: f32 = 133
            }
            "Idle_Alt2" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_idle2.anm"
                }
                startFrame: f32 = 133
            }
            "Idle_Var03" = AtomicClipData {
                mFlags: u32 = 1
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/base/animations/rengar_idle3.anm"
                }
                startFrame: f32 = 54
            }
            "Idle_Alt3" = AtomicClipData {
                mFlags: u32 = 4
                mMaskDataName: hash = "Tassel"
                mTrackDataName: hash = "Tassel"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = "assets/repath/characters/rengar/skins/skin02/animations/rengar_skin02_idle3.anm"
                }
                startFrame: f32 = 54
            }
        }
        mMaskDataMap: map[hash,embed] = {
            "UpperBody" = MaskData {
                mWeightList: list[f32] = {
                    0
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    1
                    1
                    1
                    0
                    0
                    0
                    0
                    1
                    1
                    0
                    0
                    0
                    0
                    0
                    1
                    1
                    1
                    0
                    1
                    1
                    0
                    0
                    0
                }
            }
            "Hood" = MaskData {
                mWeightList: list[f32] = {
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    1
                    1
                }
            }
            "Tassel" = MaskData {
                mId: u32 = 1
                mWeightList: list[f32] = {
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    1
                    0
                    0
                    1
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                }
            }
            "Arm" = MaskData {
                mId: u32 = 2
                mWeightList: list[f32] = {
                    0
                    0
                    0
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    1
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    1
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    1
                    0
                    0
                    1
                    1
                }
            }
            "empty" = MaskData {
                mWeightList: list[f32] = {
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                    0
                }
            }
        }
        mTrackDataMap: map[hash,embed] = {
            "Channel" = TrackData {}
            "Recall" = TrackData {
                mPriority: u8 = 1
            }
            "Hood" = TrackData {
                mPriority: u8 = 2
            }
            "Tassel" = TrackData {
                mPriority: u8 = 3
            }
            "Actions" = TrackData {
                mPriority: u8 = 4
            }
            "Spell" = TrackData {
                mPriority: u8 = 5
            }
            "Default" = TrackData {
                mPriority: u8 = 6
            }
            "Null" = TrackData {
                mPriority: u8 = 7
            }
            "Stop" = TrackData {
                mPriority: u8 = 8
            }
            "BodyVisibility" = TrackData {
                mPriority: u8 = 9
            }
            "Loop" = TrackData {
                mPriority: u8 = 10
            }
        }
        mBlendDataTable: map[u64,pointer] = {
            13630352412601147637 = TimeBlendData { # "death" To "Idle3_TASSEL"
                mTime: f32 = 0
            }
            13630352412638955168 = TimeBlendData { # "death" To "Idle3_BASE"
                mTime: f32 = 0
            }
            13630352413954706408 = TimeBlendData { # "death" To "Idle2_TASSEL"
                mTime: f32 = 0
            }
            13630352414403126833 = TimeBlendData { # "death" To "Idle2_Base"
                mTime: f32 = 0
            }
            13630352412948705419 = TimeBlendData { # "death" To "Idle1_TASSEL"
                mTime: f32 = 0
            }
            13630352412461706982 = TimeBlendData { # "death" To "Idle1_Base"
                mTime: f32 = 0
            }
            6521702300975292661 = TimeBlendData { # "Recall" To "Idle3_TASSEL"
                mTime: f32 = 0
            }
            6521702301013100192 = TimeBlendData { # "Recall" To "Idle3_BASE"
                mTime: f32 = 0
            }
            6521702302328851432 = TimeBlendData { # "Recall" To "Idle2_TASSEL"
                mTime: f32 = 0
            }
            6521702302777271857 = TimeBlendData { # "Recall" To "Idle2_Base"
                mTime: f32 = 0
            }
            6521702301322850443 = TimeBlendData { # "Recall" To "Idle1_TASSEL"
                mTime: f32 = 0
            }
            6521702300835852006 = TimeBlendData { # "Recall" To "Idle1_Base"
                mTime: f32 = 0
            }
            6521702301854066283 = TimeBlendData { # "Recall" To "Recall_Winddown"
                mTime: f32 = 0
            }
            6521702300539534768 = TimeBlendData { # "Recall" To "Recall"
                mTime: f32 = 0
            }
            10974883660664716621 = TimeBlendData { # "ArenaGateFix" To "death"
                mTime: f32 = 0
            }
            13022361219970415949 = TimeBlendData { # "Channel_Channel" To "death"
                mTime: f32 = 0
            }
            11831733634831269197 = TimeBlendData { # "Channel_Wndup" To "death"
                mTime: f32 = 0
            }
            6347110898064735565 = TimeBlendData { # "Crit_Base" To "death"
                mTime: f32 = 0
            }
            6664513967696166221 = TimeBlendData { # "Dance_Base" To "death"
                mTime: f32 = 0
            }
            13630352413820501325 = TimeBlendData { # "death" To "death"
                mTime: f32 = 0
            }
            7794375148645694797 = TimeBlendData { # "Idle1_Base" To "death"
                mTime: f32 = 0
            }
            16132709916495887693 = TimeBlendData { # "Idle2_Base" To "death"
                mTime: f32 = 0
            }
            11409204720869883213 = TimeBlendData { # "Laugh_BASE" To "death"
                mTime: f32 = 0
            }
            3084207952482581837 = TimeBlendData { # "Run" To "death"
                mTime: f32 = 0
            }
            1141895523572694349 = TimeBlendData { # "Run_Leap" To "death"
                mTime: f32 = 0
            }
            15862765127383694669 = TimeBlendData { # "Run_NoLeap" To "death"
                mTime: f32 = 0
            }
            6427569503968214349 = TimeBlendData { # "Run2" To "death"
                mTime: f32 = 0
            }
            5488735965694967117 = TimeBlendData { # "Attack4_Actions" To "death"
                mTime: f32 = 0
            }
            13111734580252556621 = TimeBlendData { # "Spell2" To "death"
                mTime: f32 = 0
            }
            13039675255342808397 = TimeBlendData { # "Spell3" To "death"
                mTime: f32 = 0
            }
            10046748851566067021 = TimeBlendData { # "Spell3_Idle" To "death"
                mTime: f32 = 0
            }
            17825496522308500813 = TimeBlendData { # "Spell3_Run" To "death"
                mTime: f32 = 0
            }
            11994809827913678157 = TimeBlendData { # "Spell5_BASE" To "death"
                mTime: f32 = 0
            }
            897461255355809101 = TimeBlendData { # "Taunt_Base" To "death"
                mTime: f32 = 0
            }
            7714889503158615373 = TimeBlendData { # "Attack1_Actions" To "death"
                mTime: f32 = 0
            }
            7893826271730777421 = TimeBlendData { # "Attack2_BASE" To "death"
                mTime: f32 = 0
            }
            893241265303895373 = TimeBlendData { # "Attack3_BASE" To "death"
                mTime: f32 = 0
            }
            13987674971085258061 = TimeBlendData { # "Joke" To "death"
                mTime: f32 = 0
            }
            8555650310791019853 = TimeBlendData { # "Idle3_BASE" To "death"
                mTime: f32 = 0
            }
            8987452303957605709 = TimeBlendData { # "Run1_Fast_BASE" To "death"
                mTime: f32 = 0
            }
            2192249352270429517 = TimeBlendData { # "Run1_Fast_Leap" To "death"
                mTime: f32 = 0
            }
            6521702302194646349 = TimeBlendData { # "Recall" To "death"
                mTime: f32 = 0
            }
            3405941504494583117 = TimeBlendData { # "Run1_Fast" To "death"
                mTime: f32 = 0
            }
            17615913048955469133 = TimeBlendData { # "Run1_Fast_TASSEL" To "death"
                mTime: f32 = 0
            }
            9886017508763811149 = TimeBlendData { # "Idle1_TASSEL" To "death"
                mTime: f32 = 0
            }
            11374364255402376525 = TimeBlendData { # "Idle1" To "death"
                mTime: f32 = 0
            }
            14206758856262466893 = TimeBlendData { # "Idle2_TASSEL" To "death"
                mTime: f32 = 0
            }
            11302304930492628301 = TimeBlendData { # "Idle2" To "death"
                mTime: f32 = 0
            }
            11230245605582880077 = TimeBlendData { # "Idle3" To "death"
                mTime: f32 = 0
            }
            8393268201603513677 = TimeBlendData { # "Idle3_TASSEL" To "death"
                mTime: f32 = 0
            }
            2996329683201080653 = TimeBlendData { # "Taunt_TASSEL" To "death"
                mTime: f32 = 0
            }
            13590883339407506765 = TimeBlendData { # "taunt" To "death"
                mTime: f32 = 0
            }
            18356609218899393869 = TimeBlendData { # "Laugh_TASSEL" To "death"
                mTime: f32 = 0
            }
            13156647006022188365 = TimeBlendData { # "Laugh" To "death"
                mTime: f32 = 0
            }
            17876238949570624845 = TimeBlendData { # "Dance" To "death"
                mTime: f32 = 0
            }
            15317750832836427085 = TimeBlendData { # "Dance_TASSEL" To "death"
                mTime: f32 = 0
            }
            12167572168680979789 = TimeBlendData { # "Recall_Winddown" To "death"
                mTime: f32 = 0
            }
            12771797303277698381 = TimeBlendData { # "Hood_Loop" To "death"
                mTime: f32 = 0
            }
            350652854184754509 = TimeBlendData { # "Hood_Off" To "death"
                mTime: f32 = 0
            }
            15601811869485546829 = TimeBlendData { # "Hood_On_BASE" To "death"
                mTime: f32 = 0
            }
        }
        objectPath: hash = "Characters/Rengar/Animations/Skin2"
    }
}
