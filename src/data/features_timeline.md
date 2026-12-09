---
source: https://partner.steamgames.com/doc/features/timeline
timestamp: 2026-12-08
title: features_timeline.md
---

Steam Timelines
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Timelines](https://partner.steamgames.com/doc/features/timeline)
##  Overview
Steam Timeline is a feature that exists within the [Game Recording](https://store.steampowered.com/gamerecording) framework designed to make it easy for players to find, save and share gameplay moments.  
  
<https://youtu.be/YwBD0E4-EsI>
##  Requirements
Your game does not need to do anything special for the Game Recording to work, however the experience can be enhanced by adding some simple API calls to your game.  
  
The calls are primarily used to pass information to the Steam Timeline UI
**NOTE:** The overlay is automatically disabled for 'Software' app types. If you need the overlay enabled, you can do so by:  

  1. Making sure your Steam account has the Edit App Metadata permission  

  2. Navigate from the App's landing page to > Edit Steamworks Settings > Installation tab > General Installation  

  3. Check box for Enable Steam Overlay for Application  

  4. Publish


##  Integrating Steam Timeline functionality in your app
  
The Steam Timeline API calls can be found here: [ISteamTimeline](https://partner.steamgames.com/doc/api/ISteamTimeline)
##  Timeline Icons
Steam Timelines includes a set of icons ready to use for your game. You can reference them in **AddTimelineEvent** using the prefix "`steam_`". Additionally, you can generate number icons from 0-99 using the format "`steam_[number]`", e.g. "`steam_0`", "`steam_1`", etc.  
  
You can also upload custom icons for your product on the Steamworks site.  
  
Default set of icons:  
  
  
| Icon  | Name  | Description  |  
| --- | --- | --- |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/marker_2.png)  | steam_marker  | Marker  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/achievment_1.png)  | steam_achievement  | Achievement  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/attack_1.png)  | steam_attack  | Attack  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/bolt_1.png)  | steam_bolt  | Bolt  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/bookmark_1.png)  | steam_bookmark  | Bookmark  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/bug.png)  | steam_bug  | Bug  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/cart.png)  | steam_cart  | Cart  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/caution.png)  | steam_caution  | Caution  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/chat.png)  | steam_chat  | Chat  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/checkmark.png)  | steam_checkmark  | Checkmark  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/chest.png)  | steam_chest  | Chest  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/circle.png)  | steam_circle  | Circle  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/combat.png)  | steam_combat  | Combat  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/completed.png)  | steam_completed  | Completed  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/crown.png)  | steam_crown  | Crown  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/death.png)  | steam_death  | Death  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/defend.png)  | steam_defend  | Defend  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/diamond.png)  | steam_diamond  | Diamond  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/edit.png)  | steam_edit  | Edit  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/effect.png)  | steam_effect  | Effect  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/explosion.png)  | steam_explosion  | Explosion  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/fix.png)  | steam_fix  | Fix  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/flag.png)  | steam_flag  | Flag  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/gem.png)  | steam_gem  | Gem  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/group.png)  | steam_group  | Group  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/heart.png)  | steam_heart  | Heart  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/info.png)  | steam_info  | Info  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/invalid.png)  | steam_invalid  | Invalid  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/minus.png)  | steam_minus  | Minus  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/pair.png)  | steam_pair  | Pair  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/person.png)  | steam_person  | Person  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/plus.png)  | steam_plus  | Plus  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/purchase.png)  | steam_purchase  | Purchase  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/question.png)  | steam_question  | Question  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/ribbon.png)  | steam_ribbon  | Ribbon  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/screenshot.png)  | steam_screenshot  | Screenshot  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/scroll.png)  | steam_scroll  | Scroll  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/square.png)  | steam_square  | Square  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/star.png)  | steam_star  | Star  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/starburst.png)  | steam_starburst  | Starburst  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/timer.png)  | steam_timer  | Timer  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/transfer.png)  | steam_transfer  | Transfer  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/triangle.png)  | steam_triangle  | Triangle  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/trophy.png)  | steam_trophy  | Trophy  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/view.png)  | steam_view  | View  |  
| ![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/x.png)  | steam_x  | X  |  
##  Example Code
Below is a code sample for integrating Steam Timeline with Left 4 Dead. This code was used in the Steamworks video introduction linked above.  
  

//=========== Copyright (c) Valve Corporation, All rights reserved. =========== #include "cbase.h" #include "igamesystem.h" #include "gameeventlistener.h" #include "steam/steam_api.h" #include "steam/isteamtimeline.h" #include "clientterrorplayer.h" #include "fmtstr.h" //----------------------------------------------------------------------------- class L4DSteamVideo : public CAutoGameSystem, public CGameEventListener { public: // CAutoGameSystem virtual bool Init(); virtual void Shutdown(); // CGameEventListener virtual void FireGameEvent( IGameEvent* pEvent ); private: bool m_bEnabled; }; //----------------------------------------------------------------------------- bool L4DSteamVideo::Init() { ISteamTimeline *pSteamTimeline = SteamTimeline(); if ( pSteamTimeline ) { pSteamTimeline->SetTimelineGameMode( k_ETimelineGameMode_Staging ); // Create the event listeners ListenForGameEvent( "survival_round_start" ); ListenForGameEvent( "round_end" ); ListenForGameEvent( "heal_success" ); ListenForGameEvent( "player_incapacitated_start" ); } // if pSteamVideo is null then the client's steam API is not recent enough // in this case, we still init the system it just doesn't do anything m_bEnabled = pSteamTimeline != nullptr; return true; } //----------------------------------------------------------------------------- void L4DSteamVideo::Shutdown() { StopListeningForAllEvents(); m_bEnabled = false; } //----------------------------------------------------------------------------- void L4DSteamVideo::FireGameEvent( IGameEvent *pEvent ) { if ( !m_bEnabled ) return; int userid = pEvent->GetInt( "userid", 0 ); if ( userid != 0 && userid != C_BasePlayer::GetLocalPlayer()->GetUserID() ) return; const char* eventname = pEvent->GetName(); if ( V_strcmp( "survival_round_start", eventname ) == 0 ) { SteamTimeline()->SetTimelineGameMode( k_ETimelineGameMode_Playing ); } else if ( V_strcmp( "round_end", eventname ) == 0 ) { SteamTimeline()->SetTimelineGameMode( k_ETimelineGameMode_Staging ); } else if ( V_strcmp( "heal_success", eventname ) == 0 ) { SteamTimeline()->AddTimelineEvent( "medkit32", "Healed", CFmtStr( "Restored %d Health", pEvent->GetInt( "health_restored" ) ), 0, -5.f, 5.f, k_ETimelineEventClipPriority_Standard ); } else if ( V_strcmp( "player_incapacitated_start", eventname ) == 0 ) { C_TerrorPlayer* pAttacker = (C_TerrorPlayer*)UTIL_PlayerByUserId( pEvent->GetInt( "userid" ) ); const char* pszAttacker = pAttacker ? pAttacker->GetCharacterDisplayName() : "the world"; SteamTimeline()->AddTimelineEvent( "foo", "Incapacitated", CFmtStr( "INCAPACITATED by %s", pszAttacker ), 0, 0.f, 0.f, k_ETimelineEventClipPriority_Featured ); } } static L4DSteamVideo s_steamVideo; 
