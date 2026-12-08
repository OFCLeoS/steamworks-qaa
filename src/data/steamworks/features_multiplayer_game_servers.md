---
source: https://partner.steamgames.com/doc/features/multiplayer/game_servers
timestamp: 2026-12-08
title: features_multiplayer_game_servers.md
---

Game Servers
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Multiplayer](https://partner.steamgames.com/doc/features/multiplayer) > [Game Servers](https://partner.steamgames.com/doc/features/multiplayer/game_servers)
##  Overview
The Steam Game Servers API provides everything you need to create dedicated servers for your game. You can host these game servers yourself, or allow your community to host them for you. This is the best choice for highly competitive games (such as Dota 2) or games with persistent servers that stay around after players leave (such as Team Fortress 2).
##  Steam Server Browser
A large part of the game server experience on Steam comes from the unified server browser.  
  
Players can open the server browser from the steam client or in the [Steam Overlay](https://partner.steamgames.com/doc/features/overlay)  
![steam_server_browser.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/steam_server_browser.png)  
  
You can get the same data as the server browser with the API functions available in [ISteamMatchmakingServers](https://partner.steamgames.com/doc/api/ISteamMatchmakingServers).  
  
You can get and interact with the users favorite servers with:  

  * [ISteamMatchmaking::GetFavoriteGameCount](https://partner.steamgames.com/doc/api/ISteamMatchmaking#GetFavoriteGameCount)  

  * [ISteamMatchmaking::GetFavoriteGame](https://partner.steamgames.com/doc/api/ISteamMatchmaking#GetFavoriteGame)  

  * [ISteamMatchmaking::AddFavoriteGame](https://partner.steamgames.com/doc/api/ISteamMatchmaking#AddFavoriteGame)  

  * [ISteamMatchmaking::RemoveFavoriteGame](https://partner.steamgames.com/doc/api/ISteamMatchmaking#RemoveFavoriteGame)


##  Shipping your game server
If you want to allow your community to host dedicated servers then special considerations may have to be taken when giving them access to the dedicated server files.  
See: [Distributing Your Dedicated Game Server](https://partner.steamgames.com/doc/sdk/uploading/distributing_gs) for more information
