---
source: https://partner.steamgames.com/doc/sdk/uploading/distributing_gs
timestamp: 2026-12-08
title: sdk_uploading_distributing_gs.md
---

Distributing Your Dedicated Game Server
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks SDK](https://partner.steamgames.com/doc/sdk) > [Uploading to Steam](https://partner.steamgames.com/doc/sdk/uploading) > [Distributing Your Dedicated Game Server](https://partner.steamgames.com/doc/sdk/uploading/distributing_gs)
##  Overview
If your game clients need to connect to dedicated servers, you may use Steam to distribute your dedicated server as well. This makes it easy for you to deploy your servers and keep them up to date.
##  Creating
To distribute your dedicated game server through Steam, there are a few necessary configurations to be made.  

  1. Create a new App ID of type TOOL that will be used solely for the dedicated server for the game. You can do this yourself by visiting the "All Associated Packages, DLC, Demos and Tools" section for your app and clicking "Create new Tool" button.  

  2. Inside that new App, click Edit Steamworks Settings. Go to Installation -> Redistributables and turn on Dedicated Server Redistributables. This will add the various Steam SDK Redist depots to the application.  

  3. Switch to the publish tab and publish the change.

You can now upload a new depot to the dedicated server app containing just your dedicated server binaries.  
  
You also need to create a `steam_appid.txt` file, which contains only your game's AppID. Include that file with your dedicated server package so that the dedicated server can run as your base appID.
##  Releasing
Your dedicated server has a release checklist similar to other types of products in Steamworks. You'll need to complete the required items listed on the right-hand side of your app landing page for the tool. When you're ready to release, you can use the controls to do so yourself.  
  
Here's what happens when you hit the release button for your Dedicated Server:  

  1. In most cases, you'll want your dedicated server to be able to run in anonymous mode so that you don't need the Steam Client or a specific Steam user to be signed in to run it. To enable this, use the checkbox called "Include this tool in Dedicated Server package" on the Associated Apps and Packages page for your appID. The dedicated server appID and associated depot(s) will be added to the anonymous steamcmd package (pkg 17906) to be downloadable using SteamCMD in anonymous mode.  

  2. The appID will get marked as 'released' so that you can actually run the server via SteamCMD.

  
If you don't have the controls to release your own tool (typically if Valve manually created your tool sometime in the past) then you'll need this to be done by a Valve representative. You can [contact Valve here](https://help.steampowered.com/en/wizard/HelpWithPublishing).
##  Running
You should then test that the dedicated server is downloadable and can run following the instructions on the [SteamCMD page](https://developer.valvesoftware.com/wiki/SteamCMD).  
  
Optionally, you could also add the dedicated server App ID to packages that contain the base game so that the server will show up in the library under tools.
