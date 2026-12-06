#PROP_text
type: string = "PROP"
version: u32 = 3
linked: list[string] = {}
entries: map[hash,embed] = {
    "Characters/Rengar/Skins/Skin0" = SkinCharacterDataProperties {
        skinAudioProperties: embed = skinAudioProperties {
            bankUnits: list2[embed] = {
                BankUnit {
                    name: string = "Rengar_Base_SFX"
                    bankPath: list[string] = {
                        "ASSETS/Sounds/Wwise2016/SFX/Characters/Rengar/Skins/Base/Rengar_Base_SFX_audio.bnk"
                        "ASSETS/Sounds/Wwise2016/SFX/Characters/Rengar/Skins/Base/Rengar_Base_SFX_events.bnk"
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
                        "Play_sfx_Rengar_RengarEFinalMAX_hit"
                        "Play_sfx_Rengar_RengarEFinalMAX_missilelaunch"
                        "Play_sfx_Rengar_RengarManager_buffactivate"
                        "Play_sfx_Rengar_RengarNewPassiveBuffDash_buffactivate"
                        "Play_sfx_Rengar_RengarQ_buffactivate"
                        "Play_sfx_Rengar_RengarQ_hit"
                        "Play_sfx_Rengar_RengarQ_OnCast"
                        "Play_sfx_Rengar_RengarQAttack_hit"
                        "Play_sfx_Rengar_RengarQbuff_OnBuffActivate"
                        "Play_sfx_Rengar_RengarQbuff_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarR_buffactivate2"
                        "Play_sfx_Rengar_RengarR_buffactivateheartbeat"
                        "Play_sfx_Rengar_RengarR_OnBuffActivate"
                        "Play_sfx_Rengar_RengarR_OnBuffDeactivate"
                        "Play_sfx_Rengar_RengarR_OnCast"
                        "Play_sfx_Rengar_RengarRTeamIndicator_buffactivate"
                        "Play_sfx_Rengar_RengarW_OnCast"
                        "Play_sfx_Rengar_RengarWArmorMR_buffactivate"
                        "Play_sfx_Rengar_RengarWBuff_buffactivate"
                        "Play_sfx_Rengar_Taunt3D_buffactivate"
                        "Stop_sfx_Rengar_RengarManager_buffactivate"
                        "Stop_sfx_Rengar_RengarQ_buffactivate"
                        "Stop_sfx_Rengar_RengarQbuff_OnBuffActivate"
                        "Stop_sfx_Rengar_RengarR_buffactivateheartbeat"
                        "Stop_sfx_Rengar_RengarR_OnBuffActivate"
                        "Stop_sfx_Rengar_RengarR_OnBuffDeactivate"
                    }
                }
                BankUnit {
                    name: string = "Rengar_Base_VO"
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
