---
source: https://partner.steamgames.com/doc/features/workshop/curated
timestamp: 2026-12-08
title: features_workshop_curated.md
---

Item Type: Curated
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Workshop](https://partner.steamgames.com/doc/features/workshop) > [Item Type: Curated](https://partner.steamgames.com/doc/features/workshop/curated)
<< [Back to Steam Workshop Overview](https://partner.steamgames.com/doc/features/workshop)  
  
  
The defining characteristic of a curated Steam Workshop is that as the developer, you will need to approve each item and you'll probably need an item server (Or to use the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory)) for managing ownership of the items. This process affords a lot of control over the items that get added to your game, but typically involves at least a small amount of work to accept each new item.  
  
Within a Curated Workshop, the items posted in the Workshop are not available for direct use by other customers via the Workshop, but are instead presented in a queue for customers to vote on. This voting gives you data on which items are desired by the most users and helps you filter out incomplete or inappropriate submissions.
##  Why To Use
The Curated Workshop model is useful for your game if you:  

  * **Need to assign specific attributes to each item.** If you are accepting items such as weapons via the Workshop, it may be important for you to be able to assign the attributes of the weapon such as speed, power, damage, reload time, etc. in order to best balance the gameplay in your title.  

  * **Want tight control over the content added to your game.** Depending on how you've set up your game, you can accept items in two different ways:  

    * **Download and build** - If you want to download the assets to your local machine and include it in your game depots. This gives you the opportunity to edit or modify the item if you need to optimize or wish to impose strict style guides to each of your items.  

    * **Direct to client** - If you want each accepted item to download directly to clients as needed. This will allow item authors to update their creations to address bugs.  



##  Getting Started
You can get started right away by setting up your curated Workshop page, adding a simple form within your game, and posting guidelines and style guide information for potential item creators. To upload content to the Workshop, you'll need to integrate the [ISteamUGC](https://partner.steamgames.com/doc/api/ISteamUGC) API (See the [Steam Workshop Implementation Guide](https://partner.steamgames.com/doc/features/workshop/implementation)). This will let item authors start coming up with ideas and posting their items to your Workshop for evaluation by the community. We typically suggest that you ask item authors to post finished items to the Workshop. If you allow users to post incomplete work or mere concepts, then you will need to figure out what the process would be that those concepts get turned into real items, which typically becomes a difficult to scale up in any meaningful way.  
  
Once you have your Workshop up and running, you can be working on integrating with the [Steam Microtransactions](https://partner.steamgames.com/doc/features/microtransactions) API and the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory) in anticipation of selling the accepted items. When you have your store ready to go, you can then start accepting items, setting payment rules, and selling those items.
##  Integration Work
Here are some of the typical components to think about for integration of the Curated Workshop model with your game:  

  * **Accepting entries from item authors** - You'll need a tool for item authors to upload their entries to your Workshop. This can be as simple as a form in your game or it can be a stand-alone app. You can start off with a basic uploader that just asks the item-maker to select a .zip file and a preview image, or you can build more validation into your submission path. For example, Team Fortress 2 started with just a submission form that asked the item author to pick a .zip file and preview image. But as we iterated on the process, we added a test environment and validation to make sure that the file that was submitted to the Workshop would be easier to integrate into the game.  
  
As part of the information you provide to potential Workshop item authors, you'll also want to create a style guide and potentially a set of guidelines about the kinds of content you are looking for and the kinds of content you don't wish to see posted.  
  
Once a user has uploaded an item to the Workshop from your submission tool, it's good practice to take the user to the page for the item they just posted. This will allow them to accept any agreements they have not already accepted, such as the Steam Subscriber Agreement or Workshop Agreement.  

  * **Integrating the item into your game (optional)** - If you need to assign special attributes to an item, such as the effects of a weapon or anything else that the creator cannot define during upload, you'll need to download the item from the Workshop website and include the content in your depots. Along the way, you'll need to assign any appropriate attributes and make any necessary edits. The amount of work at this step will depend on how much validation your submission tool is doing and what the quality of content is that you are getting from item authors.  

  * **Or, download on the fly** - If you don't need to clean up items or set special attributes to items yourself, you can make calls to get the owned items directly from the Workshop content servers. You'll use ISteamInventory (if using the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory)), get a list of items that the user owns. Then for each item that the user owns, check to see if it is a Workshop item, then:  

    * Call [ISteamUGC::GetItemState](https://partner.steamgames.com/doc/api/ISteamUGC#GetItemState) with the workshop item ID and see if `k_EItemStateNeedsUpdate` is set or if `k_EItemStateInstalled` is not set.  

    * Call [ISteamUGC::DownloadItem](https://partner.steamgames.com/doc/api/ISteamUGC#DownloadItem) if appropriate  

    * Wait for the [ISteamUGC::DownloadItemResult_t](https://partner.steamgames.com/doc/api/ISteamUGC#DownloadItemResult_t) callback and make the content available in game  

  * **Inventory Service & Creating item definitions** - If your items are to be sold in-game or otherwise granted to a limited number of users, then you'll need an item server (or you can use the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory)) to track ownership of each item so your game knows which clients have permission to equip the item. This inventory service will also be necessary for selling these items or for managing random drops or other events that trigger drops of items to customers.  

  * **Adding Payment Rules** - Once you are ready to start selling your items, Steam will need to know which Workshop items are associated with which item definitions in your item server or in the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory). This link establishes payment rules so that Steam knows which users to allocate the appropriate portion of revenue from each sale of the item. So when your inventory service triggers a sale through the [Steam Microtransactions](https://partner.steamgames.com/doc/features/microtransactions) API, Steam will know which Workshop item has been purchased and will take care of the right revenue calculation and payments to the author(s) of that item.  
  
You can manage your payment rules by clicking on the "Enter New Payment Rules" option under the Workshop tab of the Steamworks settings page for your app.  
  

  * **Selling the items** - If you plan to have a store to sell these items, you can create the UI for the store yourself within your own game or you can make use of the Steam Item Store. For each purchase, Steam will take care of the back-end details such as:  

    * Collecting and maintaining bank and tax information on each Workshop item author  

    * Calculating and issuing appropriate payouts to each item author based on the items sold  

    * Witholding necessary income tax for each item author  

    * Issuing end of year tax documents to each item author  



##  Getting Items to Customers
With the Curated Workshop model, there are a number of ways you can allow customers to get the items:  

  * **Sold in an in-game store via microtransactions** - If you are using your own inventory service, this will require integration with the [Steam Microtransactions](https://partner.steamgames.com/doc/features/microtransactions) API. Or you can use the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory), which also includes a customizable Item Store to easily list and sell items.  

  * **Random item drops** - This will require an item server (or you can use the [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory)) to manage the drops and to keep a record of ownership for each item.  

  * **Bundled as DLC** - This typically involves less overall infrastructure, but will require that you work out payment terms on your own with the Workshop contributors. For each item sold as DLC or as part of a DLC, you'll need to come to your own agreement with the Workshop author as to how much you'll pay them (either a one-time payment (easier) or ongoing royalty percentage (requires ongoing work for you). You'll also need to keep track of these payments and may need to calculate necessary tax witholding and issue appropriate tax forms depending on where you are doing business.  

  * **Just add the items to the game for free to everyone** - This requires minimal infrastructure, but also probably won't motivate a very high level of quality of submission from item authors.


