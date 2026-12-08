---
source: https://partner.steamgames.com/doc/features/remoteplay
timestamp: 2026-12-08
title: features_remoteplay.md
---

Steam Remote Play
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Remote Play](https://partner.steamgames.com/doc/features/remoteplay)
##  Overview
Extend your Steam gaming experience to your [phone](https://store.steampowered.com/remoteplay_phone/), [tablet](https://store.steampowered.com/remoteplay_tablet/) or [TV](https://store.steampowered.com/remoteplay_tv/) using the Steam Remote Play feature with the [Steam Link app](https://store.steampowered.com/steamlink/about/). Steam Remote Play is also used to play your own game remotely when logged into Steam on another computer, and when inviting friends to play using [Remote Play Together](https://steamcommunity.com/games/593110/announcements/detail/3032537193879549687).  
  
Each computer or device connected via Remote Play has its own session. You can find out more about connected devices using the [ISteamRemotePlay Interface](https://partner.steamgames.com/doc/api/ISteamRemotePlay)  
  
If you have optimized your game for remote play on various types of devices, or your game works well with Remote Play Together, you can check the appropriate feature checkboxes in the Basic Info section of the Store Page admin on the partner site, and your game will show up when customers search for games that work well for those use cases.  
  
![RemotePlayFeatures_1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/RemotePlayFeatures_1.png)
##  Remote Play Together
  
Checking this feature allows users to invite their Steam Friends to join the game as though they were sitting at the same computer playing together. Only the host needs to own and install the game, while additional players connect through Steam Remote Play streaming technology.  
  
This feature is enabled automatically for games that are listed with Local Multiplayer, Local Co-op, or Shared/Split Screen capability, but you can enable or disable it yourself to match whether this feature is appropriate for your game.  
  
Users can invite friends from their friends list in the Steam overlay, and if you want, you can create UI to invite friends directly from your game using the [ISteamRemotePlay::BSendRemotePlayTogetherInvite](https://partner.steamgames.com/doc/api/ISteamRemotePlay#BSendRemotePlayTogetherInvite)() function.
##  Remote Play Testing
  
It's possible to use Remote Play Together and set up your game to allow the public to test it with developers without ever getting the files downloaded to their computers. This could be used for focus testing of new content, press walkthroughs, virtual trade shows, etc.  
  
[https://www.youtube.com/watch?v=XpeDNV1qUBk&feature=youtu.be](https://www.youtube.com/watch?v=XpeDNV1qUBk&feature=youtu.be)  
  

  1. Make sure the default branch has content that you're comfortable with the public downloading and seeing. For an unreleased game, this should probably be an empty depot.  

  2. Create or set a password protected branch with content that you'd like to invite people to test remotely.  

  3. Go to the partner site, edit your game's Steamworks settings, select the Application tab, and choose Steam Remote Play. Select the branch that you want to use for testing, then save and publish your changes.  
  
![RemotePlayTogetherPartnerConfiguration_1.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/RemotePlayTogetherPartnerConfiguration_1.png)  
  

  4. If your game is unreleased, send a CD-key to the users you would like to invite for testing. This grants them access to the default depot, so you may want to create special purpose accounts for this.  

  5. Set up your test system to use the password protected branch. Launch the game on the test system and right click people in your friends list to invite them to join the session and play! Each session requires a fresh invitation from the developer.

  
This walkthrough assumes that you are showcasing content, but you can also use this to enable Remote Play Together on a branch and try it out privately before enabling it on your game in the Store Page settings.  
  
(NOTE: this feature requires that the test system be running a Steam client dated May 23, 2020 or newer)
##  Remote Play on Phone
  
If you have checked this feature, it means you have [created a recommended Steam Input touch controller config](https://partner.steamgames.com/doc/features/remoteplay#7) for your game, and have verified that the UI elements and font sizes work well for small handheld devices.
##  Remote Play on Tablet
  
If you have checked this feature, it means you have [created a recommended Steam Input touch controller config](https://partner.steamgames.com/doc/features/remoteplay#7) for your game, and you adapt to the various 4x3 and 16x9 aspect ratios used by tablet devices.  
  
You can use the [ISteamRemotePlay::BGetSessionClientResolution](https://partner.steamgames.com/doc/api/ISteamRemotePlay#BGetSessionClientResolution)() function to get information about the remote device aspect ratio and resolution.
##  Remote Play on TV
  
If you have checked this feature, that means you have full controller support for your game, and have verified that the UI elements and font sizes work well for viewing at a distance on a TV.
##  HOWTO: Add Touch Controller Config
  
Take a look at the [Optimizing For Remote Play](https://steamcommunity.com/games/593110/announcements/detail/1599264607941629464) blog post for some examples and best practices.  
  

  1. Begin streaming to your mobile device. On your computer go to the Steam controller configuration for your game. Remove any unnecessary bindings not used by your game, and add any custom bindings used by your game. For more information see <https://partner.steamgames.com/doc/features/steam_controller/getting_started_for_players>  
  
![TouchBindings.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/TouchBindings.PNG)  
  

  2. On your mobile device start streaming your game, click the [...] button and drag any newly bound controls onto the screen. Adjust the layout and size of each button as desired. For more information see the [introduction support article](https://support.steampowered.com/kb_article.php?ref=4022-PFJX-8276) and the more detailed [visual guide](https://steamcommunity.com/sharedfiles/filedetails/?id=1888830141).  

  3. Once you are happy with your configuration and are ready to publish it, go to the controller configuration for your game in Steam (while streaming to your mobile device), click the settings button and click Export Layout. Save it as a new Personal binding and give it an appropriate name such as 'Official Touch Controller Configuration for GAME' and a useful description.  

  4. Then click the settings button and click Layout Details, which will copy a URL for your configuration to the clipboard.  

  5. Go to the partner site and edit Steamworks Settings → Application → Steam Input. Under Steam Input Default Touch Configuration select Custom Configuration. Click the "Add Custom Configuration" button and paste the URL for your new config, and click Save.  
  
![TouchPartnerConfiguration.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/TouchPartnerConfiguration.png)  
  

  6. Publish your updated Steamworks settings for your game, as you would normally.

  
If you want to change your official configuration, you have to publish a new config, as you would with the Steam Controller.
##  HOWTO: Advanced Touch Controller Config
  
If your game has multiple game modes, you can set up an actionset with unique layout for each game mode.  
  
Simply add an actionset to the touch controller configuration for your game, cycle through the actionsets on your mobile device and setup the layout for them, and then call the SteamInput APIs to change to the appropriate actionset at runtime.  
  
For example, if you wanted to add a menu actionset, you could do it like this:  
  
![TouchBindings_1.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/TouchBindings_1.PNG)  
  
![TouchLayoutMenu.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/TouchLayoutMenu.png)  
  

#include "steam/isteaminput.h" void GameInit() { SteamInput()->Init(); } void GameQuit() { SteamInput()->Shutdown(); } void GameLoop() { GameInit(); while ( bRunning ) { const InputActionSetHandle_t k_ActionSetGame = 1; const InputActionSetHandle_t k_ActionSetMenu = 2; SteamInput()->ActivateActionSet( STEAM_INPUT_HANDLE_ALL_CONTROLLERS, BInMenu() ? k_ActionSetMenu : k_ActionSetGame ); ... } GameQuit(); } 
