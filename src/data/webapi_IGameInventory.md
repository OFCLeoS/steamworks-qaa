---
source: https://partner.steamgames.com/doc/webapi/IGameInventory
timestamp: 2026-12-08
title: webapi_IGameInventory.md
---

IGameInventory Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks Web API Reference](https://partner.steamgames.com/doc/webapi) > [IGameInventory Interface](https://partner.steamgames.com/doc/webapi/IGameInventory)
The primary interface to interact with the [features/inventory/economy](https://partner.steamgames.com/doc/features/inventory/economy).  
See also: [ISteamEconomy](https://partner.steamgames.com/doc/webapi/ISteamEconomy).  
  
For more info on how to use the Steamworks Web API please see the [Web API Overview](https://partner.steamgames.com/doc/webapi_overview).
##  GetHistoryCommandDetails
GET https://partner.steam-api.com/IGameInventory/GetHistoryCommandDetails/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **appid**  | uint32  | ✔  | appid of game  |  
| **steamid**  | uint64  | ✔  | The steam ID of the account to operate on  |  
| **command**  | string  | ✔  | The command to run on that asset  |  
| **contextid**  | uint64  | ✔  | The context to fetch history for  |  
| **arguments**  | string  | ✔  | The arguments that were provided with the command in the first place  |  
  
  
  
**NOTE:** This call requires a publisher API key to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!
##  GetUserHistory
GET https://partner.steam-api.com/IGameInventory/GetUserHistory/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **appid**  | uint32  | ✔  | appid of game  |  
| **steamid**  | uint64  | ✔  | The Steam ID to fetch history for  |  
| **contextid**  | uint64  | ✔  | The context to fetch history for  |  
| **starttime**  | uint32  | ✔  | Start time of the history range to collect  |  
| **endtime**  | uint32  | ✔  | End time of the history range to collect  |  
  
  
  
**NOTE:** This call requires a publisher API key to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!
##  HistoryExecuteCommands
POST https://partner.steam-api.com/IGameInventory/HistoryExecuteCommands/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **appid**  | uint32  | ✔  | appid of game  |  
| **steamid**  | uint64  | ✔  | The asset ID to operate on  |  
| **contextid**  | uint64  | ✔  | The context to fetch history for  |  
| **actorid**  | uint32  | ✔  | A unique 32 bit ID for the support person executing the command  |  
  
  
  
**NOTE:** This call requires a publisher API key to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!
##  SupportGetAssetHistory
GET https://partner.steam-api.com/IGameInventory/SupportGetAssetHistory/v1/  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **appid**  | uint32  | ✔  | appid of game  |  
| **assetid**  | uint64  | ✔  | The asset ID to operate on  |  
| **contextid**  | uint64  | ✔  | The context to fetch history for  |  
  
  
  
**NOTE:** This call requires a publisher API key to use this method. As such this API **MUST** be called from a secure server, and can never be used directly by clients!
##  UpdateItemDefs
POST https://partner.steam-api.com/IGameInventory/UpdateItemDefs/v0001  
| Name  | Type  | Required  | Description  |  
| --- | --- | --- | --- |  
| **key**  | string  | ✔  | Steamworks Web API publisher authentication key.  |  
| **appid**  | uint32  | ✔  | appid of game  |  
| **itemdefs**  | JSON array  | ✔  | One or more Item Definitions, presented as a JSON array, to be updated or created.  |  
  
**Response**  
The output from this method will be a JSON object.  

  * **response**  

    * **success** - True if the method was successful. If the asset server is returning false, it should set error to a string that explains why.  

    * **error** - a string describing why this call failed. This message will be recorded in the error log, which is available under the Economy tab on the Steamworks site.  

    * **failed** - an array of item definition IDs that were successfully updated by this call.

  
**Example code**  

curl --request POST \ --header "Content-Type: application/x-www-form-urlencoded" \ --form appid=30400 \ --form 'itemdefs=[{"appid":"30400","itemdefid":"418","type":"item","display_type":"bag","name":"Bag of Stuff","description":"This bag contains stuff.","background_color":"993300","tradable": true,"marketable": true,"commodity": true,"tags":"class:human;type:bag"}, {"appid": "30400","itemdefid":"403","type":"item","display_type":"cat","name":"Cat of Bags","description":"This cat contains multitudes."}]' "https://api.steampowered.com/IGameInventory/UpdateItemDefs/v0001?key=xxxxxx"
  
**Example Output**  

{ "result": { "updated": [ "418", "403" ], "failed": [], "success": true } }
Once you have completed all the updates to the item definitions, if you've modified the marketable or tradeable flags, make a call to [FlushAssetAppearanceCache](https://partner.steamgames.com/doc/webapi/IEconService#FlushAssetAppearanceCache) to immediately update the state of the associated items on the market. This call executes an expensive server operation so should only be done after all updates are completed and only when these flags have been modified.
