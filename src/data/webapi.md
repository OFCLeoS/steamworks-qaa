---
source: https://partner.steamgames.com/doc/webapi
timestamp: 2026-12-08
title: webapi.md
---

Steamworks Web API Reference
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi)
Welcome to the Steamworks Web API Reference!  
  
Here you will find a complete listing of the currently supported Web API interfaces and methods.  
  
To learn more about how to use the Steamworks Web API please see the [Web API Overview](https://partner.steamgames.com/doc/webapi_overview).  
  
If you are using the client API in your application, then you can find documentation for that on the [Steamworks API Reference](https://partner.steamgames.com/doc/api).  
  
  
| Interface  | Description  |  
| --- | --- |  
| [IBroadcastService](https://partner.steamgames.com/doc/webapi/IBroadcastService)  | Provides access to Steam broadcasts.  |  
| [ICheatReportingService](https://partner.steamgames.com/doc/webapi/ICheatReportingService)  | This service allows your game to report cheats and cheaters to the [features/anticheat#VAC](https://partner.steamgames.com/doc/features/anticheat#VAC) system and provides the toolset behind the [Game Bans](https://partner.steamgames.com/doc/features/anticheat#GameBans) system.  |  
| [ICloudService](https://partner.steamgames.com/doc/webapi/ICloudService)  | Steam Cloud API for use with cross-platform saves.  |  
| [IEconMarketService](https://partner.steamgames.com/doc/webapi/IEconMarketService)  | Provides restricted access to the Steam Market for partners.  |  
| [IEconService](https://partner.steamgames.com/doc/webapi/IEconService)  | Additional Steam Economy methods that provide access to Steam Trading.  |  
| [IGameInventory](https://partner.steamgames.com/doc/webapi/IGameInventory)  | The primary interface to interact with the [features/inventory/economy](https://partner.steamgames.com/doc/features/inventory/economy).  |  
| [IGameNotificationsService](https://partner.steamgames.com/doc/webapi/IGameNotificationsService)  | This is the interface used to interact with [Game Notifications](https://partner.steamgames.com/doc/features/game_notifications).  |  
| [IGameServersService](https://partner.steamgames.com/doc/webapi/IGameServersService)  | Methods to improve the administration of Steam Game Servers.  |  
| [IInventoryService](https://partner.steamgames.com/doc/webapi/IInventoryService)  | This is the interface used to access the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory).  |  
| [ILobbyMatchmakingService](https://partner.steamgames.com/doc/webapi/ILobbyMatchmakingService)  | This is the interface used to access the Steam Lobby Service.  |  
| [IPartnerFinancialsService](https://partner.steamgames.com/doc/webapi/IPartnerFinancialsService)  | Used to access information on financial reporting.  |  
| [IPlayerService](https://partner.steamgames.com/doc/webapi/IPlayerService)  | Provides additional methods for interacting with Steam Users.  |  
| [IPublishedFileService](https://partner.steamgames.com/doc/webapi/IPublishedFileService)  | Provides additional methods for interacting with Steam Workshop items.  |  
| [IPublishedFileModerationService](https://partner.steamgames.com/doc/webapi/IPublishedFileModerationService)  | Provides methods for dealing with moderation of Steam Workshop items.  |  
| [ISteamApps](https://partner.steamgames.com/doc/webapi/ISteamApps)  | Used to access data about applications on Steam.  |  
| [ISteamCommunity](https://partner.steamgames.com/doc/webapi/ISteamCommunity)  | Provides restricted access to Steam Community features.  |  
| [ISteamEconomy](https://partner.steamgames.com/doc/webapi/ISteamEconomy)  | A secondary interface to interact with the [features/inventory/economy](https://partner.steamgames.com/doc/features/inventory/economy).  |  
| [ISteamGameServerStats](https://partner.steamgames.com/doc/webapi/ISteamGameServerStats)  | Interface to get and interact with game server stats.  |  
| [ISteamLeaderboards](https://partner.steamgames.com/doc/webapi/ISteamLeaderboards)  | Used to access Steam leaderboards.  |  
| [ISteamMicroTxnSandbox](https://partner.steamgames.com/doc/webapi/ISteamMicroTxnSandbox)  | Exposes the [ISteamMicroTxn](https://partner.steamgames.com/doc/webapi/ISteamMicroTxn) interface with a dummy database for development and testing purposes.  |  
| [ISteamMicroTxn](https://partner.steamgames.com/doc/webapi/ISteamMicroTxn)  | This is the interface used to support [Microtransactions (In-Game Purchases)](https://partner.steamgames.com/doc/features/microtransactions).  |  
| [ISteamNews](https://partner.steamgames.com/doc/webapi/ISteamNews)  | Provides access to the Steam News functionality.  |  
| [ISteamPublishedItemSearch](https://partner.steamgames.com/doc/webapi/ISteamPublishedItemSearch)  | Allows partners to globally search the content of their [Steam Workshop](https://partner.steamgames.com/doc/features/workshop).  |  
| [ISteamPublishedItemVoting](https://partner.steamgames.com/doc/webapi/ISteamPublishedItemVoting)  | Allows partners to access the voting information of the content in their [Steam Workshop](https://partner.steamgames.com/doc/features/workshop).  |  
| [ISteamRemoteStorage](https://partner.steamgames.com/doc/webapi/ISteamRemoteStorage)  | Primary interface for interacting with the [Steam Workshop](https://partner.steamgames.com/doc/features/workshop) and User Generated Content (UGC).  |  
| [ISiteLicenseService](https://partner.steamgames.com/doc/webapi/ISiteLicenseService)  | APIs for the Steam Site License program (commercial licenses for multi-user sites such as PC Cafes, VR Arcades, Universities, etc)  |  
| [ISteamUserAuth](https://partner.steamgames.com/doc/webapi/ISteamUserAuth)  | Used to access information about users.  |  
| [ISteamUserStats](https://partner.steamgames.com/doc/webapi/ISteamUserStats)  | Used to access information about users.  |  
| [ISteamUser](https://partner.steamgames.com/doc/webapi/ISteamUser)  | Used to access information and interact with users.  |  
| [ISteamWebAPIUtil](https://partner.steamgames.com/doc/webapi/ISteamWebAPIUtil)  | Provides miscellaneous Web API related functionality through utility methods.  |  
| [IStoreService](https://partner.steamgames.com/doc/webapi/IStoreService)  | Used to access public information from the Steam Store.  |  
| [IUserReviewsService](https://partner.steamgames.com/doc/webapi/IUserReviewsService)  | Methods for reading Steam user reviews.  |  
| [IWorkshopService](https://partner.steamgames.com/doc/webapi/IWorkshopService)  | Additional [Steam Workshop](https://partner.steamgames.com/doc/features/workshop) service methods for publishers. See [ISteamRemoteStorage](https://partner.steamgames.com/doc/webapi/ISteamRemoteStorage) to interact with Steam Workshop items directly.  |
