---
source: https://partner.steamgames.com/doc/features/overlay
timestamp: 2026-12-08
title: features_overlay.md
---

Steam Overlay
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Overlay](https://partner.steamgames.com/doc/features/overlay)
##  Overview
The Steam overlay is a piece of the Steam user interface that can be activated over the top of almost any game launched through Steam. It lets the user access the friends list, web browser, chat, and in-game DLC purchasing.  
  
The default key for a user to access the overlay while in a game is SHIFT+TAB, but they can change it in their Steam->Settings dialog.
##  Requirements
Your game does not need to do anything special for the overlay to work, it automatically hooks into any game launched from Steam! While in development and running your game in a debugger, the overlay is loaded when you call [SteamAPI_Init](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_Init). As such you'll need to make sure to call [SteamAPI_Init](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_Init) prior to initializing the OpenGL/D3D device, otherwise it won't be able to hook the device creation.  
  
The overlay supports games that use DirectX 7 - 12, OpenGL, Metal, and Vulkan. The overlay will not be active in software-rasterized games.  
  
macOS: Overlay support for 10.15 (Catalina) requires adding entitlements to your build configuration. Details are provided on the [platforms](https://partner.steamgames.com/doc/store/application/platforms) page.
**NOTE:** The overlay is automatically disabled for 'Software' app types. If you need the overlay enabled, you can do so by:  

  * Making sure your Steam account has the Edit App Metadata permission  

  * Navigate from the App's landing page to > Edit Steamworks Settings > Installation tab > General Installation  

  * Check box for Enable Steam Overlay for Application  

  * Publish


##  Activating the overlay from your app
There are a set of functions in the Steamworks API that give you direct access to triggering the game overlay.  

  * [ISteamFriends::ActivateGameOverlay](https://partner.steamgames.com/doc/api/ISteamFriends#ActivateGameOverlay)  
This function can open the game overlay to the dialog specified.  

  * [ISteamFriends::ActivateGameOverlayToUser](https://partner.steamgames.com/doc/api/ISteamFriends#ActivateGameOverlayToUser)  
This function can open the game overlay to the dialog specified, with the user passed in as context.  

  * [ISteamFriends::ActivateGameOverlayToWebPage](https://partner.steamgames.com/doc/api/ISteamFriends#ActivateGameOverlayToWebPage)  
This function can open the game overlay to its web browser, and loads the specified url. It needs to be a full url, e.g. <http://www.steamgames.com/>.  

  * [ISteamFriends::ActivateGameOverlayToStore](https://partner.steamgames.com/doc/api/ISteamFriends#ActivateGameOverlayToStore)  
This function can open the game overlay to the buy DLC for the current game (see [Downloadable Content (DLC)](https://partner.steamgames.com/doc/store/application/dlc) for more info)  

  * [ISteamUtils::SetOverlayNotificationPosition](https://partner.steamgames.com/doc/api/ISteamUtils#SetOverlayNotificationPosition)  
Sets which corner of the screen you want notifications ('toasts') to appear. Default is the bottom-right corner of the screen.  

  * [ISteamUtils::IsOverlayEnabled](https://partner.steamgames.com/doc/api/ISteamUtils#IsOverlayEnabled)  
Returns true if the overlay is running & the user can access it. The overlay process could take a few seconds to start & hook the game process, so this function will initially return false while the overlay is loading.


##  Communication from the overlay to your game
The following signals (callbacks) are sent from Steam to your game, based on user action in the overlay:  

  * [GameOverlayActivated_t](https://partner.steamgames.com/doc/api/ISteamFriends#GameOverlayActivated_t)  
Posted when game overlay activates or deactivates. The game can use this to pause or resume single player games.  

  * [GameServerChangeRequested_t](https://partner.steamgames.com/doc/api/ISteamFriends#GameServerChangeRequested_t)  
Posted when the user selects a friends game to join, contains details about the game server to join.  

  * [GameLobbyJoinRequested_t](https://partner.steamgames.com/doc/api/ISteamFriends#GameLobbyJoinRequested_t)  
Posted when the user selects a friends game to join, contains details about the lobby to join.


##  Frequently Asked Questions
**NOTE:** You may find additional answers on the customer facing support site such as this topic: [Steam Community Overlay does not Activate](https://support.steampowered.com/kb_article.php?ref=9394-yofv-0014).
#### Q. Why is the Steam overlay crashing my app?
**A.** The Steam overlay is used in thousands of games and as such it has been very thoroughly tested and is rarely the cause of a crash. However, because of the way it injects itself into the game, it does often expose memory leaks or memory corruption in the usage of your rendering API that may not have impacted game play.  
  
To diagnose overlay crashes with DirectX for example, try to determine how D3D got into a bad state by using the d3d debug runtime with all (info/warning/error/notice) level spew turned on. It might give some hints to orphaned d3d resources. If you don’t find anything that way there may be a more general memory corruption issue. If these always occur on shutdown then it’s likely a shutdown ordering issue with the game not cleaning up as it shuts down.  
  
If after debugging the app is still crashing in the overlay, please notify us in the [Steamworks Development Group](http://steamcommunity.com/groups/steamworks/discussion).
#### Q. Why isn't the Steam overlay showing up in my app?
**A.** First ensure that you meet the [Requirements](https://partner.steamgames.com/doc/features/overlay#requirements) above. If you do meet the requirements and it's still not showing up, make sure you're launching the app through the Steam client, either directly from the lobby/quick launch list, or by calling [SteamAPI_RestartAppIfNecessary](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_RestartAppIfNecessary).
#### Q. My game is using D3D12 on Win7, and the Steam overlay is not working. Why?
**A.** Please refer to this [Microsoft document](https://microsoft.github.io/DirectX-Specs/d3d/D3D12onWin7.html#add-support-to-d3d11on12) on how to add Steam overlay support.
#### Q. My game runs in a browser. Can the Overlay work in that?
**A.** The Steam Overlay requires a game consistently render frames, not pausing rendering or rendering only part of the screen based on dirty rects. Unfortunately, web browsers do not support this model. A workaround for web based games is to host an embedded Chromium inside a native application, with a D3D window and input forwarding to the embedded Chromium. That can be setup to render in offscreen mode, which then renders the resulting chromium texture each frame in the native app. Partners often use CEF to do this, though this is not an easy task.
