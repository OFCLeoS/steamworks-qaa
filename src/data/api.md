---
source: https://partner.steamgames.com/doc/api
timestamp: 2026-12-08
title: api.md
---

Steamworks API Reference
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks API Reference](https://partner.steamgames.com/doc/api)
Welcome to the Steamworks API Reference!  
  
This section provides a complete listing of everything available in the Steamworks API. You should head over to the [Steamworks API Overview](https://partner.steamgames.com/doc/sdk/api) before diving in to get setup using the Steamworks API.  
  
For an overview of features provided by the Steamworks API take a look at [Features](https://partner.steamgames.com/doc/features).  
  
If you are using the Web API, you can find documentation for it on the [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi).  
  
  
| Interface  | Description  |  
| --- | --- |  
| [ISteamApps](https://partner.steamgames.com/doc/api/ISteamApps)  | Exposes a wide range of information and actions for applications and [Downloadable Content (DLC)](https://partner.steamgames.com/doc/store/application/dlc).  |  
| [ISteamAppTicket](https://partner.steamgames.com/doc/api/ISteamAppTicket)  | Interface to get app ownership data. This is used by the Steam DRM wrapper to let it ask about ownership with greater confidence.  |  
| [ISteamClient](https://partner.steamgames.com/doc/api/ISteamClient)  | Interface to create a new steam instance or to connect to an existing steam instance, whether it's in a different process or is local.  |  
| [ISteamController](https://partner.steamgames.com/doc/api/ISteamController)  | Steam Controller support API (deprecated and replaced with ISteamInput)  |  
| [ISteamFriends](https://partner.steamgames.com/doc/api/ISteamFriends)  | Interface to access information about individual users and interact with the [Steam Overlay](https://partner.steamgames.com/doc/features/overlay).  |  
| [ISteamGameCoordinator](https://partner.steamgames.com/doc/api/ISteamGameCoordinator)  | Functions for sending and receiving messages from the Game Coordinator.  |  
| [ISteamGameServer](https://partner.steamgames.com/doc/api/ISteamGameServer)  | Provides the core of the Steam Game Servers API.  |  
| [ISteamGameServerStats](https://partner.steamgames.com/doc/api/ISteamGameServerStats)  | Functions to allow game servers to set stats and achievements on players.  |  
| [ISteamHTMLSurface](https://partner.steamgames.com/doc/api/ISteamHTMLSurface)  | Interface for rendering and interacting with HTML pages.  |  
| [ISteamHTTP](https://partner.steamgames.com/doc/api/ISteamHTTP)  | A small and easy to use HTTP client to send and receive data from the web.  |  
| [ISteamInput](https://partner.steamgames.com/doc/api/ISteamInput)  | Interface for supporting Xbox, PlayStation, Switch and Steam Controllers.  |  
| [ISteamInventory](https://partner.steamgames.com/doc/api/ISteamInventory)  | Steam Inventory query and manipulation API.  |  
| [ISteamMatchmaking](https://partner.steamgames.com/doc/api/ISteamMatchmaking)  | Functions for clients to access matchmaking services, favorites, and to operate on game lobbies.  |  
| [ISteamMatchmakingServers](https://partner.steamgames.com/doc/api/ISteamMatchmakingServers)  | Functions which provide access to the game server browser.  |  
| [ISteamMusic](https://partner.steamgames.com/doc/api/ISteamMusic)  | Functions to control music playback in the steam client.  |  
| [ISteamNetworking](https://partner.steamgames.com/doc/api/ISteamNetworking)  | Networking functions for making connections and sending data between clients, traversing NATs when possible.  |  
| [ISteamNetworkingSockets](https://partner.steamgames.com/doc/api/ISteamNetworkingSockets)  | Newer networking API. Higher performance API that relays data through the Valve network and protects player IP addresses.  |  
| [ISteamNetworkingUtils](https://partner.steamgames.com/doc/api/ISteamNetworkingUtils)  | Misc networking utilities useful when using [ISteamNetworkingSockets](https://partner.steamgames.com/doc/api/ISteamNetworkingSockets)  |  
| [ISteamRemotePlay](https://partner.steamgames.com/doc/api/ISteamRemotePlay)  | Functions for getting information about Steam Remote Play sessions.  |  
| [ISteamRemoteStorage](https://partner.steamgames.com/doc/api/ISteamRemoteStorage)  | Provides functions for reading, writing, and accessing files which can be stored remotely in the Steam Cloud.  |  
| [ISteamScreenshots](https://partner.steamgames.com/doc/api/ISteamScreenshots)  | Functions for adding screenshots to the user's screenshot library.  |  
| [ISteamTimeline](https://partner.steamgames.com/doc/api/ISteamTimeline)  | Functions for adding events to the game recording timeline.  |  
| [ISteamUGC](https://partner.steamgames.com/doc/api/ISteamUGC)  | Functions to create, consume, and interact with the [Steam Workshop](https://partner.steamgames.com/doc/features/workshop).  |  
| [ISteamUser](https://partner.steamgames.com/doc/api/ISteamUser)  | Functions for accessing and manipulating Steam user information.  |  
| [ISteamUserStats](https://partner.steamgames.com/doc/api/ISteamUserStats)  | Provides functions for accessing and submitting stats, achievements, and leaderboards.  |  
| [ISteamUtils](https://partner.steamgames.com/doc/api/ISteamUtils)  | Interface which provides access to a range of miscellaneous utility functions.  |  
| [ISteamVideo](https://partner.steamgames.com/doc/api/ISteamVideo)  | Provides functions to interface with the Steam video and broadcasting platforms.  |  
| [SteamEncryptedAppTicket](https://partner.steamgames.com/doc/api/SteamEncryptedAppTicket)  | Utilities to decode/decrypt encrypted application tickets.  |  
| [steam_api](https://partner.steamgames.com/doc/api/steam_api)  | Provides the core foundation to initialize and access the Steamworks API.  |  
| [steam_gameserver](https://partner.steamgames.com/doc/api/steam_gameserver)  | Provides the core foundation to initialize and access the Steamworks GameServer API.  |
