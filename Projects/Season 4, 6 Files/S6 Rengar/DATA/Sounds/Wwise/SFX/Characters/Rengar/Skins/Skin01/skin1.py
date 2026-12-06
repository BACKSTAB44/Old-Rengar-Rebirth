#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {}
entries: map[hash,embed] = {
    "Characters/Rengar/Skins/Skin1" = SkinCharacterDataProperties {
        skinAudioProperties: embed = skinAudioProperties {
            tagEventList: list[string] = {
                "Rengar"
                "RengarSkin01"
                "HunterRengar"
            }
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "Rengar_Skin01_SFX"
                    bankPath: list[string] = {
                        "ASSETS/Sounds/Wwise2016/SFX/Characters/Rengar/Skins/Skin01/Rengar_Skin01_SFX_audio.bnk"
                        "ASSETS/Sounds/Wwise2016/SFX/Characters/Rengar/Skins/Skin01/Rengar_Skin01_SFX_events.bnk"
                    }
                    events: list[string] = {
                        "Play_sfx_HunterRengar_RengarE_onhit"
                        "Play_sfx_HunterRengar_RengarE_OnMissileLaunch"
                        "Play_sfx_HunterRengar_RengarEFinalMAX_onhit"
                        "Play_sfx_HunterRengar_RengarEFinalMAX_OnMissileLaunch"
                        "Play_sfx_HunterRengar_RengarR_buffactivateheartbeat"
                        "Play_sfx_HunterRengar_RengarR_OnBuffActivate"
                        "Play_sfx_HunterRengar_RengarR_OnBuffDeactivate"
                        "Play_sfx_HunterRengar_RengarR_OnCast"
                        "Stop_sfx_HunterRengar_RengarR_buffactivateheartbeat"
                        "Stop_sfx_HunterRengar_RengarR_OnBuffActivate"
                        "Stop_sfx_HunterRengar_RengarR_OnBuffDeactivate"
                    }
                }
                BankUnit {
                    name: string = "Rengar_Base_VO"
                    bankPath: list[string] = {
                        "ASSETS/Sounds/Wwise2016/VO/en_US/Characters/Rengar/Skins/Base/Rengar_Base_VO_audio.bnk"
                        "ASSETS/Sounds/Wwise2016/VO/en_US/Characters/Rengar/Skins/Base/Rengar_Base_VO_events.bnk"
                        "ASSETS/Sounds/Wwise2016/VO/en_US/Characters/Rengar/Skins/Base/Rengar_Base_VO_audio.wpk"
                    }
                    events: list[string] = {
                        "Play_vo_Rengar_Attack2D"
                        "Play_vo_Rengar_Death3D"
                        "Play_vo_Rengar_Interactive_Interactive2DChampionSpecific1"
                        "Play_vo_Rengar_Interactive_Interactive2DChampionSpecific2"
                        "Play_vo_Rengar_Interactive_Interactive2DChampionSpecific3"
                        "Play_vo_Rengar_Interactive_Interactive2DChampionSpecific4"
                        "Play_vo_Rengar_Interactive_Interactive2DChampionSpecific5"
                        "Play_vo_Rengar_Interactive_Interactive2DChampionSpecific6"
                        "Play_vo_Rengar_Joke3D"
                        "Play_vo_Rengar_Laugh3D"
                        "Play_vo_Rengar_Move2D"
                        "Play_vo_Rengar_RengarBasicAttack2_oncast"
                        "Play_vo_Rengar_RengarBasicAttack3_oncast"
                        "Play_vo_Rengar_RengarBasicAttack_oncast"
                        "Play_vo_Rengar_RengarCritAttack_oncast"
                        "Play_vo_Rengar_RengarE_oncast"
                        "Play_vo_Rengar_RengarQ_cast"
                        "Play_vo_Rengar_RengarR_oncast"
                        "Play_vo_Rengar_RengarW_oncast"
                        "Play_vo_Rengar_Taunt3D"
                    }
                    voiceOver: bool = true
                }
            }
        }
    }
}
