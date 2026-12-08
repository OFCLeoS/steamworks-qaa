---
source: https://partner.steamgames.com/doc/api/ISteamInventory
timestamp: 2026-12-08
title: api_ISteamInventory.md
---

ISteamInventory Interface
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Steamworks API Reference](https://partner.steamgames.com/doc/api) > [ISteamInventory Interface](https://partner.steamgames.com/doc/api/ISteamInventory)
Steam Inventory query and manipulation API.  
  
See [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory) for more information.
##  Member Functions
Member functions for `ISteamInventory` are called through the global accessor function `SteamInventory()`.
##  AddPromoItem
bool AddPromoItem( SteamInventoryResult_t *pResultHandle, SteamItemDef_t itemDef );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **itemDef**  | [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t)  | The ItemDef to grant the player.  |  
  
Grant a specific one-time promotional item to the current user.  
  
This can be safely called from the client because the items it can grant can be locked down via policies in the itemdefs. One of the primary scenarios for this call is to grant an item to users who also own a specific other game. This can be useful if your game has custom UI for showing a specific promo item to the user otherwise if you want to grant multiple promotional items then use [AddPromoItems](https://partner.steamgames.com/doc/api/ISteamInventory#AddPromoItems) or [GrantPromoItems](https://partner.steamgames.com/doc/api/ISteamInventory#GrantPromoItems).  
  
Any items that can be granted MUST have a "promo" attribute in their itemdef. That promo item list a set of APPIDs that the user must own to be granted this given item. This version will grant all items that have promo attributes specified for them in the configured item definitions. This allows adding additional promotional items without having to update the game client. For example the following will allow the item to be granted if the user owns either TF2 or SpaceWar.  
  
`promo: owns:440;owns:480`  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
On success, the inventory result will include items which were granted, if any. If no items were granted because the user isn't eligible for any promotions, this is still considered a success.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**Example:**  

void CInventory::GrantPromoItems() { SteamInventory()->AddPromoItem( &s_GenerateRequestResult, 110 ); }
##  AddPromoItems
bool AddPromoItems( SteamInventoryResult_t *pResultHandle, const SteamItemDef_t *pArrayItemDefs, uint32 unArrayLength );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **pArrayItemDefs**  | const [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | The list of items to grant the user.  |  
| **unArrayLength**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of items in `pArrayItemDefs`.  |  
  
Grant a specific one-time promotional item to the current user.  
  
This can be safely called from the client because the items it can grant can be locked down via policies in the itemdefs. One of the primary scenarios for this call is to grant an item to users who also own a specific other game. If you want to grant a single promotional item then use [AddPromoItem](https://partner.steamgames.com/doc/api/ISteamInventory#AddPromoItem). If you want to grant all possible promo items then use [GrantPromoItems](https://partner.steamgames.com/doc/api/ISteamInventory#GrantPromoItems).  
  
Any items that can be granted MUST have a "promo" attribute in their itemdef. That promo item list a set of APPIDs that the user must own to be granted this given item. This version will grant all items that have promo attributes specified for them in the configured item definitions. This allows adding additional promotional items without having to update the game client. For example the following will allow the item to be granted if the user owns either TF2 or SpaceWar.  
  
`promo: owns:440;owns:480`  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
On success, the inventory result will include items which were granted, if any. If no items were granted because the user isn't eligible for any promotions, this is still considered a success.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**Example:**  

void CInventory::GrantPromoItems() { SteamItemDef_t newItems[2]; newItems[0] = 110; newItems[1] = 111; SteamInventory()->AddPromoItems( &s_GenerateRequestResult, newItems, 2 ); }
##  CheckResultSteamID
bool CheckResultSteamID( SteamInventoryResult_t resultHandle, CSteamID steamIDExpected );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result handle to check the Steam ID on.  |  
| **steamIDExpected**  | [CSteamID](https://partner.steamgames.com/doc/api/steam_api#CSteamID)  | The Steam ID to verify.  |  
  
Checks whether an inventory result handle belongs to the specified Steam ID.  
  
This is important when using [DeserializeResult](https://partner.steamgames.com/doc/api/ISteamInventory#DeserializeResult), to verify that a remote player is not pretending to have a different user's inventory.  
  
**Returns:** bool  
**true** if the result belongs to the target steam ID; otherwise, **false**.
##  ConsumeItem
bool ConsumeItem( SteamInventoryResult_t *pResultHandle, SteamItemInstanceID_t itemConsume, uint32 unQuantity );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **itemConsume**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | The item instance id to consume.  |  
| **unQuantity**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of items in that stack to consume.  |  
  
Consumes items from a user's inventory. If the quantity of the given item goes to zero, it is permanently removed.  
  
Once an item is removed it cannot be recovered. This is not for the faint of heart - if your game implements item removal at all, a high-friction UI confirmation process is highly recommended.  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**See Also:** [ExchangeItems](https://partner.steamgames.com/doc/api/ISteamInventory#ExchangeItems), [TransferItemQuantity](https://partner.steamgames.com/doc/api/ISteamInventory#TransferItemQuantity)  
  
**Example:**  

void CInventory::DrinkOnePotion( SteamItemInstanceID_t itemID ) { SteamInventory()->ConsumeItem( &s_ConsumeRequestResult, itemID, 1 ); }
##  DeserializeResult
bool DeserializeResult( SteamInventoryResult_t *pOutResultHandle, const void *pBuffer, uint32 unBufferSize, bool bRESERVED_MUST_BE_FALSE = false );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pOutResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **pBuffer**  | const void *  | The buffer to deserialize.  |  
| **unBufferSize**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The size of `pBuffer`.  |  
| **bRESERVED_MUST_BE_FALSE**  | bool  | This must be **false**!  |  
  
Deserializes a result set and verifies the signature bytes.  
  
This call has a potential soft-failure mode where the handle status is set to [k_EResultExpired](https://partner.steamgames.com/doc/api/steam_api#k_EResultExpired). [GetResultItems](https://partner.steamgames.com/doc/api/ISteamInventory#GetResultItems) will still succeed in this mode. The "expired" result could indicate that the data may be out of date - not just due to timed expiration (one hour), but also because one of the items in the result set may have been traded or consumed since the result set was generated. You could compare the timestamp from [GetResultTimestamp](https://partner.steamgames.com/doc/api/ISteamInventory#GetResultTimestamp) to [ISteamUtils::GetServerRealTime](https://partner.steamgames.com/doc/api/ISteamUtils#GetServerRealTime) to determine how old the data is. You could simply ignore the "expired" result code and continue as normal, or you could request the player with expired data to send an updated result set.  
  
You should call [CheckResultSteamID](https://partner.steamgames.com/doc/api/ISteamInventory#CheckResultSteamID) on the result handle when it completes to verify that a remote player is not pretending to have a different user's inventory.  
  
NOTE: The `bRESERVED_MUST_BE_FALSE` parameter is reserved for future use and should never be set to true.  
  
**Returns:** bool  
Always returns **true** and then delivers error codes via [GetResultStatus](https://partner.steamgames.com/doc/api/ISteamInventory#GetResultStatus).  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.
##  DestroyResult
void DestroyResult( SteamInventoryResult_t resultHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result handle to destroy.  |  
  
Destroys a result handle and frees all associated memory.
##  ExchangeItems
bool ExchangeItems( SteamInventoryResult_t *pResultHandle, const SteamItemDef_t *pArrayGenerate, const uint32 *punArrayGenerateQuantity, uint32 unArrayGenerateLength, const SteamItemInstanceID_t *pArrayDestroy, const uint32 *punArrayDestroyQuantity, uint32 unArrayDestroyLength );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **pArrayGenerate**  | const [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | The list of items that will be created by this call. Currently can only be 1 item!  |  
| **punArrayGenerateQuantity**  | const [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | The quantity of each item in `pArrayGenerate` to create. Currently can only be 1 item and it must be set to **1**!  |  
| **unArrayGenerateLength**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of items in `pArrayGenerate` and `punArrayGenerateQuantity`. Currently must be **1**!  |  
| **pArrayDestroy**  | const [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t) *  | The list of items that will be destroyed by this call.  |  
| **punArrayDestroyQuantity**  | const [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | The quantity of each item in `pArrayDestroy` to destroy.  |  
| **unArrayDestroyLength**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of items in `pArrayDestroy` and `punArrayDestroyQuantity`.  |  
  
Grant one item in exchange for a set of other items.  
  
This can be used to implement crafting recipes or transmutations, or items which unpack themselves into other items (e.g., a chest).  
  
The caller of this API passes in the requested item and an array of existing items and quantities to exchange for it. The API currently takes an array of items to generate but at this time the size of that array must be 1 and the quantity of the new item must be 1.  
  
Any items that can be granted MUST have an exchange attribute in their itemdef. The exchange attribute specifies a set of recipes that are valid exchanges for this item. Exchange recipes are evaluated atomically by the Inventory Service; if the supplied components do not match the recipe, or do not contain sufficient quantity, the exchange will fail.  
  
For example:  

exchange: 101x1,102x1;103x5;104x3,105x3
  
Will allow the item to be exchanged for either one #101 and one #102, five #103s or three #104s and three #105s. See the [Steam Inventory Schema](https://partner.steamgames.com/doc/features/inventory/schema) documentation for more details.  
  
**Returns:** bool  
This function returns **true** indicating success, and returns **false** when called from SteamGameServer or when `unArrayGenerateLength` or `punArrayGenerateQuantity` is not set to **1**.  
  
Exchanges that do not match a recipe, or do not provide the required amounts, will fail.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**See Also:** [ConsumeItem](https://partner.steamgames.com/doc/api/ISteamInventory#ConsumeItem), [TransferItemQuantity](https://partner.steamgames.com/doc/api/ISteamInventory#TransferItemQuantity)  
  
**Example:**  

// Find an item in the user's inventory with the given itemdef SteamItemInstanceID_t CInventory::GetItemIdFromInventory( SteamItemDef_t itemDefId ); void CInventory::Exchange() { SteamItemInstanceID_t inputItems[2]; uint32 inputQuantities[2]; inputItems[0] = GetItemIdFromInventory( 103 ); inputQuantities[0] = 3; inputItems[1] = GetItemIdFromInventory( 104 ); inputQuantities[1] = 3; SteamItemDef_t outputItems[1]; outputItems[0] = 100; uint32 outputQuantity[1]; outputQuantity[0] = 1; SteamInventory()->ExchangeItems( &s_ExchangeRequestResult, outputItems, outputQuantity, 1, inputItems, inputQuantities, 2 ); }
##  GenerateItems
bool GenerateItems( SteamInventoryResult_t *pResultHandle, const SteamItemDef_t *pArrayItemDefs, const uint32 *punArrayQuantity, uint32 unArrayLength );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **pArrayItemDefs**  | const [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | The list of items to grant the user.  |  
| **punArrayQuantity**  | const [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | The quantity of each item in `pArrayItemDefs` to grant. This is optional, pass in **NULL** to specify 1 of each item.  |  
| **unArrayLength**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of items in `pArrayItemDefs`.  |  
  
Grants specific items to the current user, for developers only.  
  
This API is only intended for prototyping - it is only usable by Steam accounts that belong to the publisher group for your game.  
  
You can pass in an array of items, identified by their [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) and optionally a second array of corresponding quantities for each item. The length of these arrays MUST match!  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**Example:**  

void CInventory::GrantTestItems() { SteamItemDef_t newItems[2]; uint32 quantities[2]; newItems[0] = 110; newItems[1] = 111; quantities[0] = 1; quantities[1] = 1; SteamInventory()->GenerateItems( &s_GenerateRequestResult, newItems, quantities, 2 ); }
##  GetAllItems
bool GetAllItems( SteamInventoryResult_t *pResultHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
  
Start retrieving all items in the current users inventory.  
  
**NOTE:** Calls to this function are subject to rate limits and may return cached results if called too frequently. It is suggested that you call this function only when you are about to display the user's full inventory, or if you expect that the inventory may have changed.  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**Example:**  

void SpaceWarItem::LoadInventory( IGameEngine *pGameEngine ) { SteamInventory()->GetAllItems( &s_RequestResult ); }
##  GetEligiblePromoItemDefinitionIDs
bool GetEligiblePromoItemDefinitionIDs( CSteamID steamID, SteamItemDef_t *pItemDefIDs, uint32 *punItemDefIDsArraySize );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **steamID**  | [CSteamID](https://partner.steamgames.com/doc/api/steam_api#CSteamID)  | The Steam ID of the user who these items are for. This should be the same as `SteamInventoryEligiblePromoItemDefIDs_t.m_steamID`.  |  
| **pItemDefIDs**  |  [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | Returns the item definition ids by copying them into this array.  |  
| **punItemDefIDsArraySize**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | This should be the length of `pItemDefIDs` and the same as `SteamInventoryEligiblePromoItemDefIDs_t.m_numEligiblePromoItemDefs`.  |  
  
Get the list of item definition ids that a user can be granted.  
  
You should call this while handling a [SteamInventoryEligiblePromoItemDefIDs_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryEligiblePromoItemDefIDs_t) call result to pull out the item definition ids.  
  
**Returns:** bool  
  
  
**See Also:** [AddPromoItem](https://partner.steamgames.com/doc/api/ISteamInventory#AddPromoItem), [AddPromoItems](https://partner.steamgames.com/doc/api/ISteamInventory#AddPromoItems)
##  GetItemDefinitionIDs
bool GetItemDefinitionIDs( SteamItemDef_t *pItemDefIDs, uint32 *punItemDefIDsArraySize );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pItemDefIDs**  |  [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | Returns the item definitions by copying them into this array.  |  
| **punItemDefIDsArraySize**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | This should be set to the length of `pItemDefIDs`. If `pItemDefIDs` is **NULL** then this will return the number of elements the array needs to hold.  |  
  
Returns the set of all item definition IDs which are defined in the App Admin panel of the Steamworks website.  
  
These item definitions may not necessarily be contiguous integers.  
  
This should be called in response to a [SteamInventoryDefinitionUpdate_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryDefinitionUpdate_t) callback. There is no reason to call this function if your game hardcodes the numeric definition IDs (eg, purple face mask = 20, blue weapon mod = 55) and does not allow for adding new item types without a client patch.  
  
**Returns:** bool  
This call returns **true** upon success. It only returns **false** if item definitions have not been loaded from the server, or no item defintions exist for the current application.  
  
If the call is successful then `punItemDefIDsArraySize` will contain the number of item definitions available.
##  GetItemDefinitionProperty
bool GetItemDefinitionProperty( SteamItemDef_t iDefinition, const char *pchPropertyName, char *pchValueBuffer, uint32 *punValueBufferSizeOut );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **iDefinition**  | [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t)  | The item definition to get the properties for.  |  
| **pchPropertyName**  | const char *  | The property name to get the value for. If you pass in **NULL** then `pchValueBuffer` will contain a comma-separated list of all the available names.  |  
| **pchValueBuffer**  | char *  | Returns the value associated with `pchPropertyName`.  |  
| **punValueBufferSizeOut**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | This should be set to the size of `pchValueBuffer`, and returns the number of bytes required to hold the value.  |  
  
Gets a string property from the specified item definition.  
Gets a property value for a specific item definition.  
  
Note that some properties (for example, "name") may be localized and will depend on the current Steam language settings (see [ISteamApps::GetCurrentGameLanguage](https://partner.steamgames.com/doc/api/ISteamApps#GetCurrentGameLanguage)). Property names are always ASCII alphanumeric and underscores.  
  
Pass in **NULL** for `pchPropertyName` to get a comma-separated list of available property names. In this mode, `punValueBufferSizeOut` will contain the suggested buffer size. Otherwise it will be the number of bytes actually copied to `pchValueBuffer`.  
  
**Returns:** bool  
This returns **true** upon success; otherwise, **false** indicating that the item definitions have not been loaded from the server, or no item definitions exist for the current application, or the property name was not found in the item definition.  
  
The associated value is returned via `pchValueBuffer`, and the total number of bytes required to hold the value is available from `punValueBufferSizeOut`. It's recommended to call this function twice, the first time with `pchValueBuffer` set to **NULL** and `punValueBufferSizeOut` set to zero to get the size required for the buffer for the subsequent call.  
  
The output looks something like this:  
`pchPropertyName` set to **NULL** :  
`appid,itemdefid,Timestamp` etc...  
`pchPropertyName` set to **"name"** :  
`SW_DECORATION_HAT`  
  
**NOTE:** Call [LoadItemDefinitions](https://partner.steamgames.com/doc/api/ISteamInventory#LoadItemDefinitions) first, to ensure that items are ready to be used before calling GetItemDefinitionProperty.
##  GetItemsByID
bool GetItemsByID( SteamInventoryResult_t *pResultHandle, const SteamItemInstanceID_t *pInstanceIDs, uint32 unCountInstanceIDs );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **pInstanceIDs**  | const [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t) *  | A list of the item instance ids to update the state of.  |  
| **unCountInstanceIDs**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The number of items in `pInstanceIDs`.  |  
  
Gets the state of a subset of the current user's inventory.  
  
The subset is specified by an array of item instance IDs.  
  
The results from this call can be serialized using [SerializeResult](https://partner.steamgames.com/doc/api/ISteamInventory#SerializeResult) and passed to other players to "prove" that the current user owns specific items, without exposing the user's entire inventory. For example, you could call this with the IDs of the user's currently equipped items and serialize this to a buffer, and then transmit this buffer to other players upon joining a game.  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.
##  GetItemPrice
bool GetItemPrice( SteamItemDef_t iDefinition, uint64 *pPrice );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **iDefinition**  | [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t)  | The item definition id to retrieve the price for  |  
| **pPrice**  |  [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)*  | The price pointer to populate. Prices are rendered in the user's [local currency](https://partner.steamgames.com/doc/store/pricing/currencies).  |  
  
After a successful call to [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices), you can call this method to get the pricing for a specific item definition.  
  
**Returns:** bool  
**true** upon success, indicating that `pPrice` has been successfully filled with the price for the given item definition id.  
**false** if the parameters are invalid or if there is no price for the given item definition id.  
  
**See Also:** [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices)
##  GetItemsWithPrices
bool GetItemsWithPrices( SteamItemDef_t *pArrayItemDefs, uint64 *pPrices, uint32 unArrayLength );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pArrayItemDefs**  |  [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | The array of item definition ids to populate  |  
| **pPrices**  |  [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)*  | The array of prices for each corresponding item definition id in pArrayItemDefs. Prices are rendered in the user's [local currency](https://partner.steamgames.com/doc/store/pricing/currencies).  |  
| **unArrayLength**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | This should be the length of `pArrayItemDefs` and `pPrices` arrays, which are derived from the result of calling [GetNumItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetNumItemsWithPrices) .  |  
  
After a successful call to [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices), you can call this method to get all the pricing for applicable item definitions. Use the result of [GetNumItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetNumItemsWithPrices) as the the size of the arrays that you pass in.  
  
**Returns:** bool  
**true** upon success, indicating that `pArrayItemDefs` and `pPrices` have been successfully filled with the item definition ids and prices of items that are for sale.  
**false** if the parameters are invalid  
  
**See Also:** [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices), [GetItemPrice](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemPrice)
##  GetNumItemsWithPrices
uint32 GetNumItemsWithPrices();
After a successful call to [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices), this will return the number of item definitions with valid pricing.  
  
**Returns:** [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  
  
**See Also:** [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices), [GetItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemsWithPrices)
##  GetResultItemProperty
bool GetResultItemProperty( SteamInventoryResult_t resultHandle, uint32 unItemIndex, const char *pchPropertyName, char *pchValueBuffer, uint32 *punValueBufferSizeOut );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The result handle containing the item to get the properties of.  |  
| **unItemIndex**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  |   |  
| **pchPropertyName**  | const char *  | The property name to get the value for. If you pass in **NULL** then `pchValueBuffer` will contain a comma-separated list of all the available names.  |  
| **pchValueBuffer**  | char *  | Returns the value associated with `pchPropertyName`.  |  
| **punValueBufferSizeOut**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | This should be set to the size of `pchValueBuffer`, and returns the number of bytes required to hold the value.  |  
  
Gets the dynamic properties from an item in an inventory result set.  
  
Property names are always composed of ASCII letters, numbers, and/or underscores.  
  
If the results do not fit in the given buffer, partial results may be copied.  
  
**Returns:** bool  
This returns **true** upon success; otherwise, **false** indicating that the inventory result handle was invalid or the provided index does not contain an item.
##  GetResultItems
bool GetResultItems( SteamInventoryResult_t resultHandle, SteamItemDetails_t *pOutItemsArray, uint32 *punOutItemsArraySize );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result handle to get the items for.  |  
| **pOutItemsArray**  |  [SteamItemDetails_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDetails_t) *  | The details are returned by copying them into this array.  |  
| **punOutItemsArraySize**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | This should be set to the length of `pOutItemsArray`. If `pOutItemsArray` is **NULL** then this will return the number of elements the array needs to hold.  |  
  
Get the items associated with an inventory result handle.  
  
**Returns:** bool  
**true** if the call was successful, otherwise **false**.  
Potential failure reasons include:  

  * `resultHandle` is invalid or the inventory result handle is not ready.  

  * `pOutItemsArray` is not large enough to hold the array.  

  * The user has no items.

  
If the call is successful then `punItemDefIDsArraySize` will contain the number of item definitions available.  
  
**Example:**  

bool bGotResult = false; std::vector<SteamItemDetails_t> vecDetails; uint32 count = 0; if ( SteamInventory()->GetResultItems( callback->m_handle, NULL, &count ) ) { vecDetails.resize( count ); bGotResult = SteamInventory()->GetResultItems( callback->m_handle, vecDetails.data(), &count ); }
##  GetResultStatus
EResult GetResultStatus( SteamInventoryResult_t resultHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result handle to get the status for.  |  
  
Find out the status of an asynchronous inventory result handle.  
  
This is a polling equivalent to registering a callback function for [SteamInventoryResultReady_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResultReady_t).  
  
**Returns:** [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  
Whether the call was successful or not.  
  
Possible values:  

  * [k_EResultPending](https://partner.steamgames.com/doc/api/steam_api#k_EResultPending) - Still in progress.  

  * [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) - Done, the request has completed successfully and the result is ready.  

  * [k_EResultExpired](https://partner.steamgames.com/doc/api/steam_api#k_EResultExpired) - Done, result ready, maybe out of date (see DeserializeResult)  

  * [k_EResultInvalidParam](https://partner.steamgames.com/doc/api/steam_api#k_EResultInvalidParam) - ERROR: Invalid API call parameters.  

  * [k_EResultServiceUnavailable](https://partner.steamgames.com/doc/api/steam_api#k_EResultServiceUnavailable) - ERROR: Service temporarily down, you may retry later.  

  * [k_EResultLimitExceeded](https://partner.steamgames.com/doc/api/steam_api#k_EResultLimitExceeded) - ERROR: Operation would exceed per-user inventory limits.  

  * [k_EResultFail](https://partner.steamgames.com/doc/api/steam_api#k_EResultFail) - ERROR: Generic error.

  
**Example:**  

void SpaceWarItem::CheckInventory( IGameEngine *pGameEngine ) { if ( s_RequestResult != 0 ) { EResult result = SteamInventory()->GetResultStatus( s_RequestResult ); if ( result == k_EResultOK ) { // Do something here } } }
##  GetResultTimestamp
uint32 GetResultTimestamp( SteamInventoryResult_t resultHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result handle to get the timestamp for.  |  
  
Gets the server time at which the result was generated.  
  
**Returns:** [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  
The timestamp is provided as Unix epoch time (Time since Jan 1st, 1970)  
  
You can compare this value against [ISteamUtils::GetServerRealTime](https://partner.steamgames.com/doc/api/ISteamUtils#GetServerRealTime) to determine the age of the result.
##  GrantPromoItems
bool GrantPromoItems( SteamInventoryResult_t *pResultHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
  
Grant all potential one-time promotional items to the current user.  
  
This can be safely called from the client because the items it can grant can be locked down via policies in the itemdefs. One of the primary scenarios for this call is to grant an item to users who also own a specific other game. If you want to grant specific promotional items rather than all of them see: [AddPromoItem](https://partner.steamgames.com/doc/api/ISteamInventory#AddPromoItem) and [AddPromoItems](https://partner.steamgames.com/doc/api/ISteamInventory#AddPromoItems).  
  
Any items that can be granted MUST have a "promo" attribute in their itemdef. That promo item list a set of APPIDs that the user must own to be granted this given item. This version will grant all items that have promo attributes specified for them in the configured item definitions. This allows adding additional promotional items without having to update the game client. For example the following will allow the item to be granted if the user owns either TF2 or SpaceWar.  
  
`promo: owns:440;owns:480`  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
On success, the inventory result will include items which were granted, if any. If no items were granted because the user isn't eligible for any promotions, this is still considered a success.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**Example:**  

void CInventory::GrantPromoItems() { SteamInventory()->GrantPromoItems( &s_GenerateRequestResult ); }
##  LoadItemDefinitions
bool LoadItemDefinitions();
Triggers an asynchronous load and refresh of item definitions.  
  
Item definitions are a mapping of "definition IDs" (integers between 1 and 999999999) to a set of string properties. Some of these properties are required to display items on the Steam community web site. Other properties can be defined by applications. There is no reason to call this function if your game hardcoded the numeric definition IDs (e.g. purple face mask = 20, blue weapon mod = 55) and does not allow for adding new item types without a client patch.  
  
**Returns:** bool  
Triggers a [SteamInventoryDefinitionUpdate_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryDefinitionUpdate_t) callback.  
This call will always return **true**.
##  RequestEligiblePromoItemDefinitionsIDs
SteamAPICall_t RequestEligiblePromoItemDefinitionsIDs( CSteamID steamID );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **steamID**  | [CSteamID](https://partner.steamgames.com/doc/api/steam_api#CSteamID)  | The Steam ID of the user to request the eligible promo items for.  |  
  
Request the list of "eligible" promo items that can be manually granted to the given user.  
  
These are promo items of type "manual" that won't be granted automatically. An example usage of this is an item that becomes available every week.  
  
After calling this function you need to call [GetEligiblePromoItemDefinitionIDs](https://partner.steamgames.com/doc/api/ISteamInventory#GetEligiblePromoItemDefinitionIDs) to get the actual item definition ids.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [SteamInventoryEligiblePromoItemDefIDs_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryEligiblePromoItemDefIDs_t) call result.  
Returns [k_uAPICallInvalid](https://partner.steamgames.com/doc/api/steam_api#k_uAPICallInvalid) if the `steamID` is not a valid individual account.
##  RequestPrices
SteamAPICall_t RequestPrices();
  
Request prices for all item definitions that can be purchased in the user's local currency. A [SteamInventoryRequestPricesResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryRequestPricesResult_t) call result will be returned with the user's local currency code. After that, you can call [GetNumItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetNumItemsWithPrices) and [GetItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemsWithPrices) to get prices for all the known item definitions, or [GetItemPrice](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemPrice) for a specific item definition.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [SteamInventoryRequestPricesResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryRequestPricesResult_t) call result.  
Returns [k_uAPICallInvalid](https://partner.steamgames.com/doc/api/steam_api#k_uAPICallInvalid) if there was an internal problem.  
  
**See Also:** [GetNumItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetNumItemsWithPrices), [GetItemsWithPrices](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemsWithPrices), [GetItemPrice](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemPrice)
##  SendItemDropHeartbeat
void SendItemDropHeartbeat();
Deprecated.
##  SerializeResult
bool SerializeResult( SteamInventoryResult_t resultHandle, void *pOutBuffer, uint32 *punOutBufferSize );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **resultHandle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result handle to serialize.  |  
| **pOutBuffer**  | void *  | The buffer that the serialized result will be copied into.  |  
| **punOutBufferSize**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | This should be set to the size of `pOutBuffer`. If `pOutBuffer` is **NULL** then this will return the size required to hold the buffer.  |  
  
Serialized result sets contain a short signature which can't be forged or replayed across different game sessions.  
  
A result set can be serialized on the local client, transmitted to other players via your game networking, and deserialized by the remote players. This is a secure way of preventing hackers from lying about posessing rare/high-value items. Serializes a result set with signature bytes to an output buffer. The size of a serialized result depends on the number items which are being serialized. When securely transmitting items to other players, it is recommended to use [GetItemsByID](https://partner.steamgames.com/doc/api/ISteamInventory#GetItemsByID) first to create a minimal result set.  
  
Results have a built-in timestamp which will be considered "expired" after an hour has elapsed. See [DeserializeResult](https://partner.steamgames.com/doc/api/ISteamInventory#DeserializeResult) for expiration handling.  
  
If this is set `pOutBuffer` to **NULL** then `punOutBufferSize` will be set to the buffer size required. So you can make the buffer and then call this again to fill it with the data.  
  
**Returns:** bool  
**true** upon success, indicating that `punOutBufferSize` has been successfully filled with the size of the buffer, and if `pOutBuffer` points to a buffer of sufficient size then it is filled out as well.  
**false** under the following conditions:  

  * The function was not called by a regular user. This call is not supported on GameServers.  

  * `resultHandle` is invalid or the inventory result handle is not ready.  

  * The value passed into `punOutBufferSize` was smaller then expected and `pOutBuffer` was not **NULL**.


##  StartPurchase
SteamAPICall_t StartPurchase( const SteamItemDef_t *pArrayItemDefs, const uint32 *punArrayQuantity, uint32 unArrayLength );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pArrayItemDefs**  |  [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) *  | The array of item definition ids that the user wants to purchase.  |  
| **punArrayQuantity**  |  [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32) *  | The array of quantities of each item definition that the user wants to purchase.  |  
| **unArrayLength**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | This should be the length of `pArrayItemDefs` and `punArrayQuantity` arrays.  |  
  
Starts the purchase process for the user, given a "shopping cart" of item definitions that the user would like to buy. The user will be prompted in the Steam Overlay to complete the purchase in their local currency, funding their Steam Wallet if necessary, etc.  
  
If the purchase process was started successfully, then `m_ulOrderID` and `m_ulTransID`  
will be valid in the [SteamInventoryStartPurchaseResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryStartPurchaseResult_t) call result.  
  
If the user authorizes the transaction and completes the purchase, then the callback [SteamInventoryResultReady_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResultReady_t) will be triggered and you can then retrieve what new items the user has acquired. **NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the inventory result for when you are done with it.  
  
**Returns:** [SteamAPICall_t](https://partner.steamgames.com/doc/api/steam_api#SteamAPICall_t) to be used with a [SteamInventoryStartPurchaseResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryStartPurchaseResult_t) call result.  
Returns [k_uAPICallInvalid](https://partner.steamgames.com/doc/api/steam_api#k_uAPICallInvalid) if the input was invalid.
**Testing while in Development:** When testing StartPurchase before your app is released, all transactions made by members of the development / publishing team will be made through the Sandbox micro-transaction API internally. This means you will not be charged for the purchases made before the app is released if you are part of the Steamworks publisher.
##  TransferItemQuantity
bool TransferItemQuantity( SteamInventoryResult_t *pResultHandle, SteamItemInstanceID_t itemIdSource, uint32 unQuantity, SteamItemInstanceID_t itemIdDest );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **itemIdSource**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | The source item to transfer.  |  
| **unQuantity**  | [uint32](https://partner.steamgames.com/doc/api/steam_api#uint32)  | The quantity of the item that will be transfered from `itemIdSource` to `itemIdDest`.  |  
| **itemIdDest**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | The destination item. You can pass [k_SteamItemInstanceIDInvalid](https://partner.steamgames.com/doc/api/ISteamInventory#k_SteamItemInstanceIDInvalid) to split the source stack into a new item stack with the requested quantity.  |  
  
Transfer items between stacks within a user's inventory.  
  
This can be used to stack, split, and moving items. The source and destination items must have the same itemdef id. To move items onto a destination stack specify the source, the quantity to move, and the destination item id. To split an existing stack, pass [k_SteamItemInstanceIDInvalid](https://partner.steamgames.com/doc/api/ISteamInventory#k_SteamItemInstanceIDInvalid) into `itemIdDest`. A new item stack will be generated with the requested quantity.  
  
**NOTE:** Tradability/marketability restrictions are copied along with transferred items. The destination stack receives the latest tradability/marketability date of any item in its composition.  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
**See Also:** [ConsumeItem](https://partner.steamgames.com/doc/api/ISteamInventory#ConsumeItem), [ExchangeItems](https://partner.steamgames.com/doc/api/ISteamInventory#ExchangeItems)  
  
**Example:**  

void CInventory::CombineItems() { SteamInventoryResult_t transferResult; // split 2 items from an existing stack SteamItemInstanceID_t bigStack = GetItemIdFromInventory( ... ); SteamInventory()->TransferItemQuantity( &transferResult, bigStack, 1, k_SteamItemInstanceIDInvalid ); // move 2 from stack A to stack B SteamItemInstanceID_t originStack = GetItemIdFromInventory( ... ); SteamItemInstanceID_t destStack = GetItemIdFromInventory( ... ); SteamInventory()->TransferItemQuantity( &transferResult, originStack, 2, destStack ); }
##  TriggerItemDrop
bool TriggerItemDrop( SteamInventoryResult_t *pResultHandle, SteamItemDef_t dropListDefinition );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
| **dropListDefinition**  | [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t)  | This must refer to an itemdefid of the type "playtimegenerator". See the [inventory schema](https://partner.steamgames.com/doc/features/inventory/schema) for more details.  |  
  
Trigger an item drop if the user has played a long enough period of time.  
  
This period can be customized in two places:  

  * At the application level within Inventory Service: Playtime Item Grants. This will automatically apply to all "playtimegenerator" items that do not specify any overrides.  

  * In an individual "playtimegenerator" item definition. The settings would take precedence over any application-level settings.

  
Only item definitions which are marked as "playtime item generators" can be spawned.  
  
Typically this function should be called at the end of a game or level or match or any point of significance in the game in which an item drop could occur. The granularity of the playtime generator settings is in minutes, so calling it more frequently than minutes is not useful and will be rate limited in the Steam client. The Steam servers will perform playtime accounting to prevent too-frequent drops. The servers will also manage adding the item to the players inventory.  
  
**Returns:** bool  
This function always returns **true** when called by a regular user, and always returns **false** when called from SteamGameServer.  
  
Returns a new result handle via `pResultHandle`.  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result when you are done with it.  
  
The inventory result returned by this function will be the new item granted if the player is eligible. If the user is not eligible then it will return an empty result ('[]').  
  
**Example:**  

void CInventory::FinishGame() { SteamInventory()->TriggerItemDrop( &s_PlaytimeRequestResult, 10 ); }
##  StartUpdateProperties
SteamInventoryUpdateHandle_t StartUpdateProperties();
  
Starts a transaction request to update [dynamic properties](https://partner.steamgames.com/doc/features/inventory/dynamicproperties) on items for the current user. This call is rate-limited by user, so property modifications should be batched as much as possible (e.g. at the end of a map or game session). After calling [SetProperty](https://partner.steamgames.com/doc/api/ISteamInventory#SetProperty) or [RemoveProperty](https://partner.steamgames.com/doc/api/ISteamInventory#RemoveProperty) for all the items that you want to modify, you will need to call [SubmitUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#SubmitUpdateProperties) to send the request to the Steam servers. A [SteamInventoryResultReady_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResultReady_t) callback will be fired with the results of the operation.  
  
**Example:**  

void CInventory::FinishLevel() { SteamInventoryUpdateHandle_t updateHandle = SteamInventory()->StartUpdateProperties(); for ( SteamItemInstanceID_t itemid : m_vecItemIDs ) { SteamInventory()->SetProperty( updateHandle, itemid, "string_value", "blah" ); SteamInventory()->SetProperty( updateHandle, itemid, "bool_value", true ); SteamInventory()->SetProperty( updateHandle, itemid, "int64_value", (int64)55 ); SteamInventory()->SetProperty( updateHandle, itemid, "float_value", 123.456f ); } SteamInventoryResult_t resultHandle; SteamInventory()->SubmitUpdateProperties( updateHandle, &resultHandle ); } 
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result for [SubmitUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#SubmitUpdateProperties) when you are done with it.  
  
**Returns:** [SteamInventoryUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryUpdateHandle_t)  
  
**See Also:** [SetProperty](https://partner.steamgames.com/doc/api/ISteamInventory#SetProperty), [RemoveProperty](https://partner.steamgames.com/doc/api/ISteamInventory#RemoveProperty), [SubmitUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#SubmitUpdateProperties)
##  SubmitUpdateProperties
bool SubmitUpdateProperties( SteamInventoryUpdateHandle_t handle, SteamInventoryResult_t * pResultHandle );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **handle**  | [SteamInventoryUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryUpdateHandle_t)  | The update handle corresponding to the transaction request, returned from [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties).  |  
| **pResultHandle**  |  [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t) *  | Returns a new inventory result handle.  |  
  
Submits the transaction request to modify [dynamic properties](https://partner.steamgames.com/doc/features/inventory/dynamicproperties) on items for the current user. See [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties).  
  
**NOTE:** You must call [DestroyResult](https://partner.steamgames.com/doc/api/ISteamInventory#DestroyResult) on the provided inventory result for when you are done with it.  
  
**Returns:** bool  
  
**See Also:** [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties), [SetProperty](https://partner.steamgames.com/doc/api/ISteamInventory#SetProperty), [RemoveProperty](https://partner.steamgames.com/doc/api/ISteamInventory#RemoveProperty)
##  RemoveProperty
bool RemoveProperty( SteamInventoryUpdateHandle_t handle, SteamItemInstanceID_t nItemID, const char *pchPropertyName );  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **handle**  | [SteamInventoryUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryUpdateHandle_t)  | The update handle corresponding to the transaction request, returned from [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties).  |  
| **nItemID**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | ID of the item being modified.  |  
| **pchPropertyName**  | const char*  | The dynamic property being removed.  |  
  
Removes a [dynamic property](https://partner.steamgames.com/doc/features/inventory/dynamicproperties) for the given item.  
  
**Returns:** bool  
  
**See Also:** [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties), [SetProperty](https://partner.steamgames.com/doc/api/ISteamInventory#SetProperty), [SubmitUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#SubmitUpdateProperties)
##  SetProperty
bool SetProperty( SteamInventoryUpdateHandle_t handle, SteamItemInstanceID_t nItemID, const char *pchPropertyName, const char *pchPropertyValue ); bool SetProperty( SteamInventoryUpdateHandle_t handle, SteamItemInstanceID_t nItemID, const char *pchPropertyName, bool bValue ); bool SetProperty( SteamInventoryUpdateHandle_t handle, SteamItemInstanceID_t nItemID, const char *pchPropertyName, int64 nValue ); bool SetProperty( SteamInventoryUpdateHandle_t handle, SteamItemInstanceID_t nItemID, const char *pchPropertyName, float flValue );   
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **handle**  | [SteamInventoryUpdateHandle_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryUpdateHandle_t)  | The update handle corresponding to the transaction request, returned from [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties).  |  
| **nItemID**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | ID of the item being modified.  |  
| **pchPropertyName**  | const char*  | The dynamic property being added or updated.  |  
| **pchPropertyValue**  | const char*  | The string value being set.  |  
| **bValue**  | bool  | The boolean value being set.  |  
| **nValue**  | [int64](https://partner.steamgames.com/doc/api/steam_api#int64)  | The 64 bit integer value being set.  |  
| **flValue**  | float  | The floating point number value being set.  |  
  
Sets a [dynamic property](https://partner.steamgames.com/doc/features/inventory/dynamicproperties) for the given item. Supported value types are strings, boolean, 64 bit integers, and 32 bit floats.  
  
**Returns:** bool  
  
**See Also:** [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties), [RemoveProperty](https://partner.steamgames.com/doc/api/ISteamInventory#RemoveProperty), [SubmitUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#SubmitUpdateProperties)
##  Callbacks
These are callbacks which can be fired by calling [SteamAPI_RunCallbacks](https://partner.steamgames.com/doc/api/steam_api#SteamAPI_RunCallbacks). Many of these will be fired directly in response to the member functions of `ISteamInventory`.
##  SteamInventoryDefinitionUpdate_t
This callback is triggered whenever item definitions have been updated, which could be in response to [LoadItemDefinitions](https://partner.steamgames.com/doc/api/ISteamInventory#LoadItemDefinitions) or any time new item definitions are available (eg, from the dynamic addition of new item types while players are still in-game).  
  
This callback has no fields.  
  
**Associated Functions:** [LoadItemDefinitions](https://partner.steamgames.com/doc/api/ISteamInventory#LoadItemDefinitions)
##  SteamInventoryEligiblePromoItemDefIDs_t
Returned when you have requested the list of "eligible" promo items that can be manually granted to the given user. These are promo items of type "manual" that won't be granted automatically. An example usage of this is an item that becomes available every week.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_result**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  |  [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) upon success, any other value indicates failure.  |  
| **m_steamID**  | [CSteamID](https://partner.steamgames.com/doc/api/steam_api#CSteamID)  | The Steam ID of the user who these items are for.  |  
| **m_numEligiblePromoItemDefs**  | int  | The number of eligible promo items available for this user. You should use this to create a [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t) buffer to use with [GetEligiblePromoItemDefinitionIDs](https://partner.steamgames.com/doc/api/ISteamInventory#GetEligiblePromoItemDefinitionIDs) to get the actual ItemDefs.  |  
| **m_bCachedData**  | bool  | Indicates that the data was retrieved from the cache and not the server. This happens if the user is not logged on or can not otherwise connect to the Steam servers.  |  
  
**Associated Functions:** [RequestEligiblePromoItemDefinitionsIDs](https://partner.steamgames.com/doc/api/ISteamInventory#RequestEligiblePromoItemDefinitionsIDs)
##  SteamInventoryFullUpdate_t
Triggered when GetAllItems successfully returns a result which is newer / fresher than the last known result. (It will not trigger if the inventory hasn't changed, or if results from two overlapping calls are reversed in flight and the earlier result is already known to be stale/out-of-date.)  
The regular [SteamInventoryResultReady_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResultReady_t) callback will still be triggered immediately afterwards; this is an additional notification for your convenience.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_handle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | A new inventory result handle.  |  
##  SteamInventoryResultReady_t
This is fired whenever an inventory result transitions from [k_EResultPending](https://partner.steamgames.com/doc/api/steam_api#k_EResultPending) to any other completed state, see [GetResultStatus](https://partner.steamgames.com/doc/api/ISteamInventory#GetResultStatus) for the complete list of states. There will always be exactly one callback per handle.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_handle**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | The inventory result which is now ready.  |  
| **m_result**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  | The new status of the handle. This is equivalent to calling [GetResultStatus](https://partner.steamgames.com/doc/api/ISteamInventory#GetResultStatus).  |  
##  SteamInventoryStartPurchaseResult_t
Returned after [StartPurchase](https://partner.steamgames.com/doc/api/ISteamInventory#StartPurchase) is called.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_result**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  |  [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) upon success, any other value indicates failure.  |  
| **m_ulOrderID**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | The auto-generated order id for the initiated purchase.  |  
| **m_ulTransID**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | The auto-generated transaction id for the initiated purchase.  |  
##  SteamInventoryRequestPricesResult_t
Returned after [RequestPrices](https://partner.steamgames.com/doc/api/ISteamInventory#RequestPrices) is called.  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_result**  | [EResult](https://partner.steamgames.com/doc/api/steam_api#EResult)  |  [k_EResultOK](https://partner.steamgames.com/doc/api/steam_api#k_EResultOK) upon success, any other value indicates failure.  |  
| **m_rgchCurrency**  | char  | The string representing the user's [local currency](https://partner.steamgames.com/doc/store/pricing/currencies) code.  |  
##  Structs
These are structs which functions in ISteamInventory may return and/or interact with.
##  SteamItemDetails_t
  
  
  
| Name  | Type  | Description  |  
| --- | --- | --- |  
| **m_itemId**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | The globally unique item instance handle.  |  
| **m_iDefinition**  | [SteamItemDef_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDef_t)  | The item definition number for this item.  |  
| **m_unQuantity**  | [uint16](https://partner.steamgames.com/doc/api/steam_api#uint16)  | The current quantity of the item.  |  
| **m_unFlags**  | [uint16](https://partner.steamgames.com/doc/api/steam_api#uint16)  | This is a bitmasked collection of [ESteamItemFlags](https://partner.steamgames.com/doc/api/ISteamInventory#ESteamItemFlags).  |  
##  Enums
These are enums which are defined for use with ISteamInventory.
##  ESteamItemFlags
These are bitflags that are set in [SteamItemDetails_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemDetails_t).  
  
  
| Name  | Value  | Description  |  
| --- | --- | --- |  
| **k_ESteamItemNoTrade**  | 1 << 0  | This item is account-locked and cannot be traded or given away. This is an item status flag which is permanently attached to specific item instances.  |  
| **k_ESteamItemRemoved**  | 1 << 8  | The item has been destroyed, traded away, expired, or otherwise invalidated. This is an action confirmation flag which is only set one time, as part of a result set.  |  
| **k_ESteamItemConsumed**  | 1 << 9  | The item quantity has been decreased by 1 via [ConsumeItem](https://partner.steamgames.com/doc/api/ISteamInventory#ConsumeItem) API. This is an action confirmation flag which is only set one time, as part of a result set.  |  
##  Typedefs
These are typedefs which are defined for use with ISteamInventory.  
  
  
| Name  | Base type  | Description  |  
| --- | --- | --- |  
| **SteamInventoryResult_t**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | A handle to an asyncronous inventory result.  |  
| **SteamItemDef_t**  | [int32](https://partner.steamgames.com/doc/api/steam_api#int32)  | Types of items in your game are identified by a 32-bit "item definition number".  
Valid definition numbers are between 1 and 999999999; numbers less than or equal to zero are invalid, and numbers greater than or equal to one billion (1x10^9) are reserved for internal Steam use.  |  
| **SteamItemInstanceID_t**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | Every individual instance of an item has a globally-unique instance ID.  
This ID is unique to the combination of a player and specific item instance, and will not be transferred to another player or re-used for another item.  |  
| **SteamInventoryUpdateHandle_t**  | [uint64](https://partner.steamgames.com/doc/api/steam_api#uint64)  | Returned from the call [StartUpdateProperties](https://partner.steamgames.com/doc/api/ISteamInventory#StartUpdateProperties), which starts a transaction request to modify dynamic properties on items for the current user.  |  
##  Constants
These are constants which are defined for use with ISteamInventory.  
  
  
| Name  | Type  | Value  | Description  |  
| --- | --- | --- | --- |  
| **k_SteamInventoryResultInvalid**  | [SteamInventoryResult_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamInventoryResult_t)  | -1  | An invalid Steam inventory result handle.  |  
| **k_SteamItemInstanceIDInvalid**  | [SteamItemInstanceID_t](https://partner.steamgames.com/doc/api/ISteamInventory#SteamItemInstanceID_t)  | (SteamItemInstanceID_t)~0  | An invalid item instance id. This is usually returned when an operation has failed. It's recommended that you initialize all new item instances with this value.  |  
| **STEAMINVENTORY_INTERFACE_VERSION**  | const char *  | "STEAMINVENTORY_INTERFACE_V002"  |   |
