---
source: https://partner.steamgames.com/doc/webapi/IPlayerService
timestamp: 2026-12-08
title: webapi_IPlayerService.md
---

IPlayerService Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi) > [IPlayerService Interface](https://partner.steamgames.com/doc/webapi/IPlayerService)
Provides additional methods for interacting with Steam Users.  
  
See [ISteamUser](https://partner.steamgames.com/doc/webapi/ISteamUser) for the primary interface.  
  
**NOTE:** This is a Service interface, methods in this interface should be called with the `input_json` parameter.  
  
For more info on how to use the Steamworks Web API please see the [Web API Overview](https://partner.steamgames.com/doc/webapi_overview).
##  GetRecentlyPlayedGames
GET https://partner.steam-api.com/IPlayerService/GetRecentlyPlayedGames/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The player we're asking about  |  
| **count**  | uint32  | ✔  | The number of games to return (0/unset: all)  |  
  
Gets information about a player's recently played games
##  GetSingleGamePlaytime
GET https://partner.steam-api.com/IPlayerService/GetSingleGamePlaytime/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The player we're asking about  |  
| **appid**  | uint32  | ✔  | AppID that we're getting playtime for  |  
  
Gets information about a player's playtime for a single appID. The WebAPI key must be associated with this appID to get back results
##  GetOwnedGames
GET https://partner.steam-api.com/IPlayerService/GetOwnedGames/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The player we're asking about  |  
| **include_appinfo**  | bool  | ✔  | true if we want additional details (name, icon) about each game  |  
| **include_played_free_games**  | bool  | ✔  | Free games are excluded by default. If this is set, free games the user has played will be returned.  |  
| **appids_filter**  | uint32  | ✔  | if set, restricts result set to the passed in apps  |  
  
Returns a list of games owned by the player if their owned games/game details are visible to you.
##  GetSteamLevel
GET https://partner.steam-api.com/IPlayerService/GetSteamLevel/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The player we're asking about  |  
  
Returns the Steam Level of a user
##  GetBadges
GET https://partner.steam-api.com/IPlayerService/GetBadges/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The player we're asking about  |  
  
Gets badges that are owned by a specific user
##  GetCommunityBadgeProgress
GET https://partner.steam-api.com/IPlayerService/GetCommunityBadgeProgress/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API user authentication key.  |  
| **steamid**  | uint64  | ✔  | The player we're asking about  |  
| **badgeid**  | int32  | ✔  | The badge we're asking about  |  
  
Gets all the quests needed to get the specified badge, and which are completed  

