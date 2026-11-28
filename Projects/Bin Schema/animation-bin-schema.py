# Animation BIN Schema Reference — Flint
# Generated: 2026-11-28T17:30:19.977180700+00:00
# WADs: 348 | Animation BINs parsed: 3048 | Failed: 0
# Classes: 91 | Fields: 214
# Each class block is a SUPERSET: every field any instance of that class carried,
# merged across every animation BIN in the install. No single real instance has them all.
# Maps sample one entry per DISTINCT value class (up to 12), so mClipDataMap shows
# one of each clip kind and mEventDataMap one of each event kind.
# mBlendDataTable keys are two packed FNV1a clip hashes, printed as "from" -> "to".
#
# Format: real ritobin block syntax — copy any block straight into a .ritobin file.

#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {
}
entries: map[hash,embed] = {
    "Characters/Aatrox/Animations/Skin21" = animationGraphData {
        mCascadeBlendValue: f32 = 0
        mClipDataMap: map[hash,pointer] = {
            "Idle1" = AtomicClipData {
                mFlags: u32 = 2
                mTrackDataName: hash = "Default"
                mAnimationResourceData: embed = AnimationResourceData {
                    mAnimationFilePath: file = 0xd70e63eddcbc777c
                }
                mEventDataMap: map[hash,pointer] = {
                    0xe0b58fed = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { 0xd67de54e }
                        mHideSubmeshList: list[hash] = { "Banner", "Wings" }
                        mStartFrame: f32 = 184
                        mEndFrame: f32 = 185
                        mFireIfAnimationEndsEarly: bool = true
                        mName: hash = "Unhide"
                        ApplyOnlyToAvatarMeshes: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x65309fbd = ParticleEventData {
                        mStartFrame: f32 = 7
                        mEffectKey: hash = "Aatrox_AA_Trail_02"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "C_Buffbone_GLB_Layout_Loc"
                                mTargetBoneName: hash = "L_Middle1"
                            }
                        }
                        mScalePlaySpeedWithAnimation: bool = true
                        mIsKillEvent: bool = false
                        mEndFrame: f32 = 200
                        mIsLoop: bool = false
                        mName: hash = 0x4ffd63fe
                        mEnemyEffectKey: hash = "Ambessa_E_AnimVFX01"
                        Scale: f32 = 0.3
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mEffectName: string = "doesnotexist.troy"
                        mIsDetachable: bool = true
                        0x4fce52ba: pointer = 0x01c0e452 {
                            0x0922eae5: f32 = 0.5
                        }
                        SkipIfPastEndFrame: bool = true
                    }
                    "Audio_Sfx" = SoundEventData {
                        mSoundName: string = "Play_sfx_Aatrox_Death3D_cast"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.5
                        mName: hash = 0xbf00e85e
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mSkipIfPastEndFrame: bool = true
                        ConditionClipTransitionType: u16 = 2
                        mEndFrame: f32 = 260
                    }
                    0x49109356 = FaceTargetEventData {
                        YRotationDegrees: f32 = -20
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 260
                        FaceTarget: u8 = 1
                        BlendInTime: f32 = 0.2
                        BlendOutTime: f32 = 0.2
                        mStartFrame: f32 = 30
                        mName: hash = 0x1ffbe16e
                    }
                    0x6fd8bac2 = JointSnapEventData {
                        mJointNameToOverride: hash = "weapon"
                        mJointNameToSnapTo: hash = "Weapon_World"
                        mStartFrame: f32 = 29
                        mEndFrame: f32 = 3
                        mFireIfAnimationEndsEarly: bool = true
                        offset: vec3 = { 0, -500, 0 }
                        mName: hash = 0x2a9d97be
                        mIsSelfOnly: bool = true
                    }
                    0x18784556 = ConformToPathEventData {
                        mMaskDataName: hash = 0x18784556
                        mBlendInTime: f32 = 0.2
                        mBlendOutTime: f32 = 0.2
                        mEndFrame: f32 = 26
                        mStartFrame: f32 = 6
                        mName: hash = 0x6db61751
                        mFireIfAnimationEndsEarly: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0xa78cdd7c = IdleParticlesVisibilityEventData {
                        mStartFrame: f32 = 52
                        mFireIfAnimationEndsEarly: bool = true
                        mShow: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x7c684d57 = StopAnimationEventData {
                        mName: hash = 0xacc653b9
                        mStopAnimationName: hash = 0xacc653b9
                        mEndFrame: f32 = 20
                        mStartFrame: f32 = 10
                    }
                    "Fade" = FadeEventData {
                        mStartFrame: f32 = 10
                        mFireIfAnimationEndsEarly: bool = true
                        mTimeToFade: f32 = 0.5
                        mTargetAlpha: f32 = 0
                        mEndFrame: f32 = 55
                        mName: hash = "Fade"
                    }
                    "Lock" = LockRootOrientationEventData {
                        mStartFrame: f32 = 8
                        JointName: hash = "Root"
                        BlendOutTime: f32 = 0.25
                        mEndFrame: f32 = 12
                    }
                    "Test" = SpringPhysicsEventData {
                        SpringToAffect: hash = 0x224657d2
                        mFireIfAnimationEndsEarly: bool = true
                        BlendOutTime: f32 = 0.1
                        mEndFrame: f32 = 20
                        mStartFrame: f32 = 5
                    }
                    "LookAt" = EnableLookAtEventData {
                        mName: hash = "LookAt"
                        mEndFrame: f32 = 80
                        mEnableLookAt: bool = false
                        mLockCurrentValues: bool = false
                        mStartFrame: f32 = 12
                    }
                }
                mTickDuration: f32 = 0.027
                mMaskDataName: hash = "Ult"
                EndFrame: f32 = 20
                startFrame: f32 = 17
                mSyncGroupDataName: hash = 0xbe6bf588
                mUpdaterResourceData: pointer = UpdaterResourceData {
                    mUpdaterDataList: list[embed] = {
                        UpdaterData {
                            Input: pointer = MoveSpeedParametricUpdater {}
                            mOutputType: u32 = 1
                            mValueProcessorDataList: list[pointer] = {
                                LinearTransformProcessorData {
                                    mMultiplier: f32 = 0.0029
                                    mIncrement: f32 = 0.1
                                }
                            }
                        }
                    }
                }
                mAnimationInterruptionGroupNames: list[hash] = { "Spell" }
                Accessorylist: list[pointer] = {
                    KeyFrameFloatMapClipAccessoryData {
                        name: hash = 0x7633ace5
                        KeyFrameFloatmap: map[f32,f32] = {
                            105 = 1
                            104 = 0
                            112 = 1
                        }
                    }
                    KeyFrameFloatMapClipAccessoryData {
                        name: hash = 0x7633ace5
                        KeyFrameFloatmap: map[f32,f32] = {
                            105 = 1
                            104 = 0
                            112 = 1
                        }
                    }
                    KeyFrameFloatMapClipAccessoryData {
                        name: hash = 0x7633ace5
                        KeyFrameFloatmap: map[f32,f32] = {
                            105 = 1
                            104 = 0
                            112 = 1
                        }
                    }
                }
            }
            "Idle_In" = SequencerClipData {
                mFlags: u32 = 8
                mClipNameList: list[hash] = { 0x8dfb9419, "Idle1" }
                mEventDataMap: map[hash,pointer] = {
                    0x057e8c38 = ParticleEventData {
                        mStartFrame: f32 = 7
                        mEffectKey: hash = "Aatrox_AA_Trail_02"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "C_Buffbone_GLB_Layout_Loc"
                                mTargetBoneName: hash = "L_Middle1"
                            }
                        }
                        mScalePlaySpeedWithAnimation: bool = true
                        mIsKillEvent: bool = false
                        mEndFrame: f32 = 200
                        mIsLoop: bool = false
                        mName: hash = 0x4ffd63fe
                        mEnemyEffectKey: hash = "Ambessa_E_AnimVFX01"
                        Scale: f32 = 0.3
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mEffectName: string = "doesnotexist.troy"
                        mIsDetachable: bool = true
                        0x4fce52ba: pointer = 0x01c0e452 {
                            0x0922eae5: f32 = 0.5
                        }
                        SkipIfPastEndFrame: bool = true
                    }
                    "Audio" = SoundEventData {
                        mSoundName: string = "Play_sfx_Aatrox_Death3D_cast"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.5
                        mName: hash = 0xbf00e85e
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mSkipIfPastEndFrame: bool = true
                        ConditionClipTransitionType: u16 = 2
                        mEndFrame: f32 = 260
                    }
                    "CameraFace" = FaceTargetEventData {
                        YRotationDegrees: f32 = -20
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 260
                        FaceTarget: u8 = 1
                        BlendInTime: f32 = 0.2
                        BlendOutTime: f32 = 0.2
                        mStartFrame: f32 = 30
                        mName: hash = 0x1ffbe16e
                    }
                    "Happy" = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { 0xd67de54e }
                        mHideSubmeshList: list[hash] = { "Banner", "Wings" }
                        mStartFrame: f32 = 184
                        mEndFrame: f32 = 185
                        mFireIfAnimationEndsEarly: bool = true
                        mName: hash = "Unhide"
                        ApplyOnlyToAvatarMeshes: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x3fb16720 = JointSnapEventData {
                        mJointNameToOverride: hash = "weapon"
                        mJointNameToSnapTo: hash = "Weapon_World"
                        mStartFrame: f32 = 29
                        mEndFrame: f32 = 3
                        mFireIfAnimationEndsEarly: bool = true
                        offset: vec3 = { 0, -500, 0 }
                        mName: hash = 0x2a9d97be
                        mIsSelfOnly: bool = true
                    }
                    0x03e5e6f5 = ConformToPathEventData {
                        mMaskDataName: hash = 0x18784556
                        mBlendInTime: f32 = 0.2
                        mBlendOutTime: f32 = 0.2
                        mEndFrame: f32 = 26
                        mStartFrame: f32 = 6
                        mName: hash = 0x6db61751
                        mFireIfAnimationEndsEarly: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x1fdaa4a4 = IdleParticlesVisibilityEventData {
                        mStartFrame: f32 = 52
                        mFireIfAnimationEndsEarly: bool = true
                        mShow: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x75361009 = SpringPhysicsEventData {
                        SpringToAffect: hash = 0x224657d2
                        mFireIfAnimationEndsEarly: bool = true
                        BlendOutTime: f32 = 0.1
                        mEndFrame: f32 = 20
                        mStartFrame: f32 = 5
                    }
                }
                mAnimationInterruptionGroupNames: list[hash] = { 0x4f56425f }
            }
            0x914db254 = SelectorClipData {
                mFlags: u32 = 2
                mSelectorPairDataList: list[embed] = {
                    SelectorPairData {
                        mClipName: hash = "Idle1"
                        mProbability: f32 = 80
                    }
                }
            }
            0x07a8c133 = ParallelClipData {
                mClipNameList: list[hash] = { "Spell4", 0xc81cc0ed }
                mFlags: u32 = 2
            }
            0xacf3975f = ParametricClipData {
                mTrackDataName: hash = "Default"
                mEventDataMap: map[hash,pointer] = {
                    0xec37ee56 = SubmeshVisibilityEventData {
                        mShowSubmeshList: list[hash] = { 0xd67de54e }
                        mHideSubmeshList: list[hash] = { "Banner", "Wings" }
                        mStartFrame: f32 = 184
                        mEndFrame: f32 = 185
                        mFireIfAnimationEndsEarly: bool = true
                        mName: hash = "Unhide"
                        ApplyOnlyToAvatarMeshes: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x28d01289 = ConformToPathEventData {
                        mMaskDataName: hash = 0x18784556
                        mBlendInTime: f32 = 0.2
                        mBlendOutTime: f32 = 0.2
                        mEndFrame: f32 = 26
                        mStartFrame: f32 = 6
                        mName: hash = 0x6db61751
                        mFireIfAnimationEndsEarly: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0x6c6a92b5 = SoundEventData {
                        mSoundName: string = "Play_sfx_Aatrox_Death3D_cast"
                        mIsLoop: bool = false
                        mIsKillEvent: bool = false
                        mStartFrame: f32 = 0.5
                        mName: hash = 0xbf00e85e
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mSkipIfPastEndFrame: bool = true
                        ConditionClipTransitionType: u16 = 2
                        mEndFrame: f32 = 260
                    }
                    "Weapon_VFX_snap" = JointSnapEventData {
                        mJointNameToOverride: hash = "weapon"
                        mJointNameToSnapTo: hash = "Weapon_World"
                        mStartFrame: f32 = 29
                        mEndFrame: f32 = 3
                        mFireIfAnimationEndsEarly: bool = true
                        offset: vec3 = { 0, -500, 0 }
                        mName: hash = 0x2a9d97be
                        mIsSelfOnly: bool = true
                    }
                    "VFX_Trail" = ParticleEventData {
                        mStartFrame: f32 = 7
                        mEffectKey: hash = "Aatrox_AA_Trail_02"
                        mParticleEventDataPairList: list[embed] = {
                            ParticleEventDataPair {
                                mBoneName: hash = "C_Buffbone_GLB_Layout_Loc"
                                mTargetBoneName: hash = "L_Middle1"
                            }
                        }
                        mScalePlaySpeedWithAnimation: bool = true
                        mIsKillEvent: bool = false
                        mEndFrame: f32 = 200
                        mIsLoop: bool = false
                        mName: hash = 0x4ffd63fe
                        mEnemyEffectKey: hash = "Ambessa_E_AnimVFX01"
                        Scale: f32 = 0.3
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mEffectName: string = "doesnotexist.troy"
                        mIsDetachable: bool = true
                        0x4fce52ba: pointer = 0x01c0e452 {
                            0x0922eae5: f32 = 0.5
                        }
                        SkipIfPastEndFrame: bool = true
                    }
                    0x7827bd99 = StopAnimationEventData {
                        mName: hash = 0xacc653b9
                        mStopAnimationName: hash = 0xacc653b9
                        mEndFrame: f32 = 20
                        mStartFrame: f32 = 10
                    }
                    0xdcffad3b = SpringPhysicsEventData {
                        SpringToAffect: hash = 0x224657d2
                        mFireIfAnimationEndsEarly: bool = true
                        BlendOutTime: f32 = 0.1
                        mEndFrame: f32 = 20
                        mStartFrame: f32 = 5
                    }
                    "ShowIdle" = IdleParticlesVisibilityEventData {
                        mStartFrame: f32 = 52
                        mFireIfAnimationEndsEarly: bool = true
                        mShow: bool = true
                        mIsSelfOnly: bool = true
                    }
                    0xadf80251 = FaceTargetEventData {
                        YRotationDegrees: f32 = -20
                        mIsSelfOnly: bool = true
                        mFireIfAnimationEndsEarly: bool = true
                        mEndFrame: f32 = 260
                        FaceTarget: u8 = 1
                        BlendInTime: f32 = 0.2
                        BlendOutTime: f32 = 0.2
                        mStartFrame: f32 = 30
                        mName: hash = 0x1ffbe16e
                    }
                    0x1ea470c2 = LockRootOrientationEventData {
                        mStartFrame: f32 = 8
                        JointName: hash = "Root"
                        BlendOutTime: f32 = 0.25
                        mEndFrame: f32 = 12
                    }
                    0x69dc7eb0 = JointOrientationEventData {
                        mEndFrame: f32 = 20
                        BlendData: pointer = 0x125a3586 {
                            0xe61bf09e: f32 = 0.2
                        }
                    }
                }
                Updater: pointer = DisplacementParametricUpdater {}
                mParametricPairDataList: list[embed] = {
                    ParametricPairData {
                        mClipName: hash = 0x17991a43
                        mValue: f32 = 30
                    }
                    ParametricPairData {
                        mClipName: hash = 0x17991a43
                        mValue: f32 = 30
                    }
                }
                mFlags: u32 = 4
                mAnimationInterruptionGroupNames: list[hash] = { "Spell" }
                mMaskDataName: hash = 0xff79b33c
                0x69de8fca: bool = true
                mSyncGroupDataName: hash = 0x5b41b9b1
            }
            "Run" = ConditionFloatClipData {
                mConditionFloatPairDataList: list[embed] = {
                    ConditionFloatPairData {
                        mClipName: hash = "Run_Base"
                        mValue: f32 = 480
                        mHoldAnimationToHigher: f32 = 450
                        mHoldAnimationToLower: f32 = 2
                    }
                    ConditionFloatPairData {
                        mClipName: hash = "Run_Base"
                        mValue: f32 = 480
                        mHoldAnimationToHigher: f32 = 450
                        mHoldAnimationToLower: f32 = 2
                    }
                }
                Updater: pointer = MoveSpeedParametricUpdater {}
                mChangeAnimationMidPlay: bool = true
                mFlags: u32 = 2
                SyncFrameOnChangeAnim: bool = true
                DontStompTransitionClip: bool = true
                mChildAnimDelaySwitchTime: f32 = 1
                mPlayAnimChangeFromBeginning: bool = true
                mAnimationInterruptionGroupNames: list[hash] = { 0x4f56425f }
            }
            "Run" = ConditionBoolClipData {
                Updater: pointer = IsHomeguardParametricUpdater {}
                mChangeAnimationMidPlay: bool = true
                mTrueConditionClipName: hash = "Run_Homeguard"
                mFalseConditionClipName: hash = 0xc380648a
                mChildAnimDelaySwitchTime: f32 = 0.3
                DontStompTransitionClip: bool = true
                mFlags: u32 = 2
                SyncFrameOnChangeAnim: bool = true
                mPlayAnimChangeFromBeginning: bool = true
            }
            "Run_Homeguard" = SwitchIntClipData {
                driver: pointer = 0x608a3ee7 {}
                SwitchIntPairDataList: list[embed] = {
                    SwitchIntPairData {
                        ClipName: hash = 0x54314a9f
                        value: i32 = 1
                    }
                    SwitchIntPairData {
                        ClipName: hash = 0x54314a9f
                        value: i32 = 1
                    }
                    SwitchIntPairData {
                        ClipName: hash = 0x54314a9f
                        value: i32 = 1
                    }
                }
                ChangeAnimationMidPlay: bool = true
            }
        }
        mMaskDataMap: map[hash,embed] = {
            "Ult" = MaskData {
                mWeightList: list[f32] = { 0, 0, 0 }
                Mid: u32 = 1
            }
        }
        mTrackDataMap: map[hash,embed] = {
            "BuffPose" = TrackData {
                mPriority: u8 = 2
                mBlendMode: u8 = 1
                mBlendWeight: f32 = 0.7
            }
        }
        mBlendDataTable: map[u64,pointer] = {
            "Dance_Loop" -> "Death" = TimeBlendData {
                mTime: f32 = 0
            }
            0x4c364faa -> "Run_Base" = TransitionClipBlendData {
                mClipName: hash = "Q3_INTO_Run"
            }
        }
        objectPath: hash = "Characters/Aatrox/Animations/Skin21"
        mSyncGroupDataMap: map[hash,embed] = {
            0xbe6bf588 = SyncGroupData {
                mType: u32 = 1
            }
        }
        mUseCascadeBlend: bool = true
    }
}
