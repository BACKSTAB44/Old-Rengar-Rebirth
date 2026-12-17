# CHANGELOG:

*Compared to Renghub's mod, this one changes the following:*

**- ANIMATIONS -**

>**- Attack** animations fully restored to the old ones.  
**-** Emote animations are now smooth rather than snappy, matching the Season 6.  
**-** Bush/ULT Idle animation reverted back to S6 functionality (moved to Regular Idle animations).  
**-** Tail Physics removed, as old Rengar didn't have it.  
**-** Recall animation once again plays during **Leap**.  
**- Tiamat** animation once again plays during **Leap**.  
**- Tiamat** once again copies the full **Q** animation.  
**- Leap** no longer glitches towards its animation end.  
**- Q** animation fully restored to the old one.  
**- Q** no longer snaps Rengar to the target, now he properly turns around, matching the S6 **Q**.  
**- Q/W/E** animations no longer play during death.  
**- W** animation fully restored to the old one.  
**- W** animation no longer plays on top of "*emote*" animations (CTRL + 1/2/3/4).  
**- E** animation once again plays after **Q** / **AA**.  
**- E** no longer changes Rengar's facing direction during the Leap.  
**-** Rengar is no longer sliding in **W** animation if he uses it together with **E** mid-air.  
**- R** reverted to changing Rengar's Run animation only after entering stealth.  
**-** TimeBlendData adjusted to fully match Season 6 values.

**- VISUALS -**

>**-** Increased visibility of **Leap** and **W** VFX on low settings, matching S6.  
**- Leap** range indicator reverted back to the old one for Night Hunter skin.  
**- Leap** range no longer disappears at screen's edge.  
**- Leap** range now disappears gradually rather than instantly, matching S6.  
**- Q** on-hit visuals' positioning adjusted.  
**- Q** Trails VFX size reduced to the old one.  
**- Q** Trails VFX timing adjusted to match Season 6 behavior.  
**- Q** Trails VFX no longer fails to play if **Q** is used multiple times in a same sequence.  
**- Q** Trails VFX no longer plays at the start of **Leap** if **Emp Q** is activated prior to the jump.  
**- Q** Trails VFX no longer plays twice for **Emp Q**.  
**- Emp Q** Attack Speed "Glow" VFX removed.  
**- W** Glow VFX size reduced to match the old one.  
**- Emp W** Glow VFX duration changed to 2s to match the Empowered MS.  
**- Emp E** onhit texture's size slightly increased, matching the old one.  
**- R** Heart VFX on Base/SSW/Nighthunter skins no longer disappears.  
**- R** Heart VFX removed for Headhunter skin, as old Headhunter didn't have it.  
**- R** Target Glow VFX improved to match the old looks.  
**- R** Activation VFX on Headhunter and Night Hunter reverted to the old one.  
**- R** Activation VFX on Headhunter no longer keeps playing even if you cancel **R**.  
**- R** Activation VFX no longer turns Headhunter chromas into Base Headhunter for a moment.  
**- R** Exclamation Mark size slightly reduced.  
**- R** Exclamation Mark no longer pulsates and moves around.  
**- R** Exclamation Mark is no longer misplaced for some champs (e.g. Nightbringer Yasuo).  
**- R** Body texture on Headhunter reverted to the old one.  
**-** The VFX surrounding the "**R** Exclamation Mark" have been removed.  
**-** Rengar is no longer transparent after leaving **R** stealth.

**- SOUNDS -**

>**-** Dance SFX now correctly loops along with the animation.  
**-** Emote SFX volume adjusted to match Season 6.  
**-** Death SFX volume adjusted to match Season 6.  
**-** Night Hunter's Recall SFX volume adjusted to match Season 6.  
**-** Attack SFX adjusted to match Season 6.  
**-** Restored Attack SFX variations.  
**-** MAX Ferocity SFX now matches the old one, with improved quality.  
**- Leap** SFX more variations and its functionality reverted back to the old one.  
**- Q** Stab sounds significantly improved, matching the old one, with all 4 SFX variations.  
**- Q** Stab SFX timing adjusted to match Season 6 behavior.  
**- Q** Stab SFX no longer fails to play if **E** is used right after **Q**.  
**- Q** Stab SFX no longer fails to play if **Q** is used multiple times in a same sequence.  
**- Q** On-Attack SFX restored. It once again uses the old one.  
**- Q** Deactivation SFX removed, as old Rengar didn't have it.  
**- Q** Growl VO reverted to playing *on-attack* rather than *on-cast*.  
**- Emp Q** Activation now has all 3 SFX variations.  
**- Emp Q** Attack Speed SFX no longer incorrectly plays on the Night Hunter skin.  
**- W** SFX improved, matching the S6 one and it no longer fires twice each cast.  
**- E** SFX reverted back to the old ones.  
**- E** SFX variations restored.  
**- R** Ambient SFX reverted back to the old one on all skins (Base, HH, NH, SSW).  
**- R** Activation SFX reverted back to the old one on all skins.  
**- R** Deactivation SFX removed for Headhunter skin, as old Headhunter didn't have it.  
**- R** Heartbeats SFX no longer stops after casting Q on Base/NH/SSW skins.  
**- R** Warning SFX reverted to the old one.  
**- R** SFX timings and behavior adjusted to fully mimic Season 6.  
**-** Kha'Zix Interaction VO changed to the old behavior.  
**-** Restored VO line for winning "*The Hunt is On!*".  
**- All sounds:** Reverted to their S6 encoding settings.

**- MISCELLANEOUS -**

>**-** Mod restructured, made it way easier to work on for someone new. I want to ensure the Rebirth mod stays around, so this is for the people who might continue the work after me.  
**-** Added Bonetooth stack count in HUD.  
**-** Enforced changes to make sure the mod stays working long-term.  
**-** Mod fully debloated.  
**-** File count reduced from 417 to 185.  
**-** All .DDS converted to .TEX (modern format).  
**-** All .SCO converted to .SCB (modern format).  
**-** Rewritten a lot of code to modern Riot standards.  
**-** More compact code (25.000+ lines thinner).  
**-** Mod thumbnail added for supported mod-loaders.  
**-** Open sourced, check [Github](https://github.com/BACKSTAB44/Old-Rengar-Rebirth.git) and [GDrive](https://drive.google.com/drive/folders/17wvzPI16-7v2034s4K1XfgrLlE1PdZ7m).  
**-** Disabled skin-hacking.  
**-** Better optimization for low-end PCs.  
**-** Cracked all hashed info.  
**-** Disabled Headhunter chromas.  
**-** Restored *region (Ixtal)*, *race (Vastaya)* and *apperance (Feline)* traits for Headhunter chromas. They're now properly recognized for special interactions with other champions.

‎

*The mod fixes a total of* ***26 live bugs*** *from the* [***RENGAR BUGS LIST***](https://www.reddit.com/r/Rengarmains/comments/1loa2ad/megapost_all_rengar_bugs/) *as well:‎*

>**- E** and **W** animations [play during the **Leap**](https://youtu.be/8d1e-Zh8EWo?t=32).  
**- W** animation [not lingering](https://youtu.be/8d1e-Zh8EWo?t=9) if Rengar casts **W** together with other actions.  
**- "*****Q\_Cas*****"** VFX [goes ahead](https://www.youtube.com/watch?v=d3vy5_FHiEg) of **Q** anim if his attack speed is low enough, its speed remains the same  
**- "*****Q\_Cas*****"** VFX [plays at the start of **Leap**](https://youtu.be/K3Hemjh_w28) if **Q** is activated prior to the jump.  
**- "*****Q\_Cas*****"** VFX [plays twice for Emp **Q**](https://youtu.be/r7EMeKskaC0).  
**-** Emp **Q** “*ASBuff*” SFX plays inside the target instead of the Rengar itself – Creating [issues like this](https://youtu.be/app4V5Ormvg).  
**-** Right as Rengar casts **R** while he’s walking, his "*Run*" animation [glitches out for a second](https://youtu.be/UnL2MhJQ-Vs).  
**- Q** VO playing [oncast](https://youtu.be/etlfp2TVz1c) instead of onattack fixed  
**-** "*Bush Idle*" anim [breaks](https://youtu.be/tQv62w5tHZ8) if **R** cancels while in bush.  
**- Q** "*on-hit*" SFX [doesn't play](https://youtu.be/NxUbzXnZtO8) for Regular **Q** if he: activates it > gets 4 Ferocity and jumps with it.  
**-** When casting **E** mid-air, its animation [keeps playing](https://youtu.be/XLNeLf9QgVg) even when he starts walking,  
**- Q** [has no onhit visuals](https://imgur.com/a/oIGdi0J) that **AA**s play, e.g [Blood](https://imgur.com/a/plJMCHi).  
**-** **E** [sometimes cancels](https://youtu.be/2S6KiaDo0Vc) **Q**'s "onhit" sound event.  
**- Tiamat** [not copying **Q**](https://github.com/ArdaSenyurek/Rengar-Bugs/issues/32) animation, fixed.  
**- Q** onHit SFX [playing twice](https://github.com/ArdaSenyurek/Rengar-Bugs/issues/20), fixed  
**-** "***Q\_Cas***" VFX [playing twice](https://github.com/ArdaSenyurek/Rengar-Bugs/issues/36) on Night Hunter, fixed  
***- "Q\_Cas"*** VFX [not playing](https://github.com/ArdaSenyurek/Rengar-Bugs/issues/110) while in bush/ult, fixed  
**‎- E** VFX [clipping into the ground](https://github.com/ArdaSenyurek/Rengar-Bugs/issues/118) after a flash, fixed  
**-** Some parts of Headhunter's "***R body***" texture [being transparent](https://imgur.com/a/23PmHmc), fixed.  
**-** Leap Range [disappearing](https://youtu.be/xXbHYecIK3Q) at the edge of the screen, fixed.  
**-** **Q** [stopping Base **R** Heartbeats SFX](https://youtu.be/rFUvTCrUKn4). fixed.‎  
**-** "*Dance*" SFX [not looping](https://youtu.be/cZUFahMlOMA) along with the animation, fixed.  
**- ULT**'s "eyes" indicator [is misplaced](https://youtu.be/XBhIWUZfxuk) on Nightbringer Yasuo, fixed.  
**-** *Skin5/6/7* (HH chromas) don't have all metaDataTags (like *faction/apperance*), fixed.  
**-** Missing Bonetooth VO on winning "The Hunt is On!", fixed.  
**-** Empowered tooltips [not displaying cooldown](https://github.com/ArdaSenyurek/Rengar-Bugs/issues/68), fixed.

