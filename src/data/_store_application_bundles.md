---
source: https://partner.steamgames.com/doc//store/application/bundles
timestamp: 2026-12-08
title: _store_application_bundles.md
---

Bundles
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Store Presence](https://partner.steamgames.com/doc/store) > [Applications](https://partner.steamgames.com/doc/store/application) > [Bundles](https://partner.steamgames.com/doc/store/application/bundles)
##  Overview
Steam Bundles is a feature that allows multiple products to be bundled together at a discount to provide additional value and benefit to your best fans.  
  
![BundlePurchaseOption2.jpg](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/BundlePurchaseOption2.jpg)  
  
There are two types of Bundles to handle common scenarios:  
  

  1. **Complete The Set** - Customers that purchase this type of Bundle will pay for, and receive, just the items in that bundle that they don't already have in their Steam library. This is most useful for bundles such as "Collector Pack" or "Franchise Pack" or "Developer Pack" that include two or more products (including games, software, or DLC). The customer can purchase one of these bundles as long as there is one or more item in the bundle they do not already have in their account. Customers can buy a complete the set bundle for themselves, or purchase one as a gift for a friend. In the gift situation, the complete the set rules still apply: the transaction will only charge for the items the recipient does not yet own.   
  

  2. **Must Purchase Together** - This is useful for bundles such as "Soundtrack Edition" or "Deluxe Edition" that include just a base game and single piece of DLC or related application (such as a Soundtrack). The customer can purchase this bundle only if they do not already have any of the products in the bundle. These types of Steam Bundles may be purchased as gifts.


##  How store bundles work
Steam Bundles work by applying a discount percentage (defined when creating the bundle) to all of the packages in the bundle not already in the account of the purchasing customer.  
  
The three scenarios illustrated below show what the customer ends up paying based on the titles they already have and what happens to the price when an item in the bundle is discounted.  
  
![DocumentationIllustration_01-02.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/DocumentationIllustration_01-02.png)
##  Why Steam Bundles?
##  A better experience for your best fans
Past Collector Packs were a bad deal for customers that already own one or more of the products in the pack. Either it made bad economic sense for those customers to purchase the pack, or they just felt bad about doing so since it looks like they were paying for products they already have. The new Steam Bundles system addresses this by allowing users to ‘complete the set’ and buy just the rest of the bundle for a discount off the items in the bundle that they don’t own.
##  Consistent Discounting
Past Complete Packs often got out of sync with pricing when the contents of the packs went on sale, resulting sometimes in the pack being more expensive than the individual items. The new Bundles system addresses this by automatically adjusting when the contents go on sale so they are proportionately always a good deal for customers and don’t require ongoing management on the part of developers. We can do this because the bundle is just a specified percentage off the current price of the items in the bundle.
##  Simplifying Regional Packages
This system also solves a number of region/low violence issues by eliminating the need to have multiple Complete Packs configured. Instead, these Bundles will just show the user the items they are able to purchase. So if a customer was in Germany, they would be purchasing a bundle and automatically get the low violence version of a game where customers in other countries would be purchasing the same bundle and automatically get the regular version of the game.
##  Creating a store bundle
When creating a new Steam Bundle there are a few key pieces, as well as some optional settings. You must enter a name, a discount, the list of packages to include, and pick the type of bundle.  
  
Note that you need the "Manage pricing and discounts" permission for any game you wish to add to a bundle.  
  

  1. To create a Steam store bundle, select "Bundles" from the "App & Packages" drop-down at the top of the Steamworks site.  

  2. From that page, you'll find a button for "Create New Bundle". Click that button.  

  3. You will be asked to name your bundle and enter a discount percentage.  

     * **Bundle Name** : This is the name of the Steam Bundle and appears on the store page for products contained in the bundle.  

     * **Store Bundle Discount** : This is the percentage to discount off the price of the individual items in the bundle being purchased by the customer. If it is a Complete The Set bundle, then the price may be different for different customers based on which and how many items in the bundle they already have in their account.  

     * **Bundle Type** : You'll need to pick Complete The Set or Must Purchase Together. See definitions in the [Overview section](https://partner.steamgames.com/doc//store/application/bundles#Overview) above.  

  4. Next, you will need to select the packages of your game to include and add any store page details desired.  

     * **List of Packages** : You'll need to pick the list of packages to include in the bundle. These should be the same store packages that are used to sell the products individually. This can include Games, Software, Movies, or DLC.  
Please see the [Packages](https://partner.steamgames.com/doc/store/application/packages) documentation for information on what packages are and how they work.  

     * **Graphical Assets (optional but recommended)** : You can upload a set of capsule images similar to what you created for your app store pages. These images are optional for Bundles, but your bundle can only appear in search results if images have been supplied. For details on the necessary graphical assets, please download our [Bundles Asset Templates](https://www.dropbox.com/scl/fo/cvkwbosmrimklcl9h0qko/AF5IPErKP-mQM_3YO1Dw2lA?rlkey=b3ad0izykq367g4luasrinw9z&dl=0). You will upload these by switching to the 'Graphical Assets' tab and uploading the desired capsule images.  

     * **Bundle Description (optional)** : You can enter a written description for your bundle. The main "About this bundle" text will appear on the bundle page above the listing of contents. The "Sale Description" text is rarely used--it will appear if your bundle is included in a curated sale that has a specially-created landing page.  

  5. **Preview Bundle In Store** : You can preview your bundle page by clicking 'Preview Bundle In Store' on the right-hand side. If you uploaded any graphical assets, you'll need to switch to the 'publish' tab and publish in order for your assets to appear on the bundle preview. The preview page may not show all your packages if some of those packages are not yet public on the store. Also, if none of the packages are currently visible, then we can't render a preview page for the bundle. You may want to preview and release your bundle after you release all the products in your bundle.  
  
![AdminUI_preview.jpg](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/AdminUI_preview.jpg)  

  6. Once you're happy with your bundle, you can release by completing the following two steps:  

     * **Publish Assets** : Switch to the 'Publish' tab and click the publish options to make sure that any graphical assets and written description are published out to public servers.  
  
![AdminUI_publish.jpg](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/AdminUI_publish.jpg)  

     * **Enable Bundle** : Click the green-colored 'Set Live' button to make your bundle live for customers. The bundle page itself should be visible immediately, but it will take a few minutes for the bundle to appear listed as a purchase option on each individual product page for the products in the bundle.  
  
![AdminUI_setLive.jpg](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/AdminUI_setLive.jpg)


##  Maintaining a Bundle
Bundles can be modified to add or remove included items, adjust discount percentage, or edit assets and/or description.
##  Adding items
If you add items to an existing Complete The Set bundle, then customers that have already purchased the bundle may do so again to purchase just the new items for the discount percentage. This can be a great way to encourage your best fans to get every item of your DLC or every title in your franchise.
##  Removing items
You can also remove items from an existing bundle at any time as long as at least two items remain in the bundle. Removing a package from a bundle does not impact existing customers of a bundle and will only affect what packages will be purchased by customers from that point forward.
##  Bundle Visibility
Bundles will appear on product store pages just like other purchase options for the game. Each bundle has its own detail page, which can optionally include branding images and a written description.
##  Bundle list on your store page
Up to three bundles can appear on your game's store page, appearing just below your other purchase options.   
  
**Default order** - By default, bundles are ordered by price starting with the least expensive bundle for the user viewing the page.  
  
**Overriding the order** - The game developer can override the order that bundles appear by pinning one or more bundles via the store page editor. To do so, visit your "Edit Store Page" for your base game, and switch to the "Special Settings" tab. You'll find a section on that tab that lets you select and order your game bundles.
##  Limits to Bundle Visibility
There are two forms of visibility limitations for bundles on Steam:  

  1. **Game Page Visibility** - A maximum of three bundles can appear on any given game store page. If more than three bundles contain that game, then a button will appear below, leading to a page that lists all valid bundles for the game.   

  2. **Country-Specific Visibility** - A bundle may become unavailable in certain countries based on the price of the packages in that bundle. 
    1. **For complete-the-set bundles** , the price of each package in the bundle after all discounts are applied must be above [Steam's minimum transaction price](https://partner.steamgames.com/pricing/minimums) in each currency ($0.49 USD adjusted for each currency). For any country where the price of the package in the bundle falls below this minimum, the bundle will become unavailable. This minimum price restriction does not apply for packages that only contain DLC apps.  

    2. **For must-purchase-together bundles** , the total cost of the bundle must be at least $0.58 USD


##  Collaborative Bundles
You can create bundles across multiple developers/publishers. For more details, please see [Creating Bundles Across Multiple Developers/Publishers](https://partner.steamgames.com/doc/store/application/bundles/collaborative)
##  Frequently Asked Questions
  * **Q. Why doesn't the bundle price look right for my developer account?**  
A. The ways that developer accounts are granted games and DLC through auto-grant licenses can confuse the bundle pricing logic. Not to worry; your bundle and the price of your bundle appears correctly to normal players.  
  

  * **Q. Is there a limit on how many Steam Bundles can contain a product?**  
A. You can create as many bundles as you wish that contain a product, but the product store page may only show a maximum of three bundles that contain that product. The store page will show the top selling bundles based on revenue.  
  

  * **Q. What are the rules for which products I can add to a Steam Bundle?**  
A. You can add any game, software, or video that you have the "Manage pricing and discounts" permission for. To edit a bundle, you also need to have one of the following permissions on each app included in the bundle: Edit App Metadata, Edit App Marketing Data, Publish App Changes To Steam.  
  

  * **Q. Can I create a Steam Bundle with games that I do not have publishing rights for?**  
A. Yes, please check out the new [Collaborative Bundles](https://partner.steamgames.com/doc/store/application/bundles/collaborative) feature.  
  

  * **Q. Can I change the display order of the packages included in the bundle?**  
A. Yes, you can drag and drop the order of the packages in your bundle to change the order in which they are displayed on the bundle store page.  
  

  * **Q. Can Steam Bundles be refunded?**  
A. Yes, the individual parts of that bundle may be refunded following the same refund rules for the type of content purchased (game, dlc, movie).  
  

  * **Q. Can I discount a Steam Bundle for a limited time or schedule a discount for a bundle?**  
A. A bundle has a set percentage that will be discounted off the calculated price of each contained item. The bundle itself cannot be discounted for a limited time, but will adjust in price based on the discounts applied to the contents of a bundle.  
  

  * **Q. Do Bundle discounts trigger wishlist notifications?**  
A. No. Setting a bundle live with a discount, or altering a bundle discount will not notify customers who have wishlisted the products inside a bundle. Wishlist notifications for discounts are only triggered when a discount is set on a package.  
  

  * **Q. How often can I adjust the contents of a Bundle?**  
A. You can add and remove items from your bundle when you need to. But you probably don't need to do this very often aside from adding new products that you've released.  
  

  * **Q. Is there a limit to how deeply I can discount a Bundle?**  
A. You can set a bundle to discount up to 95% off the contained items. However, if the average price of products in your bundle falls below the minimum transaction threshold, the bundle will not appear to customers and cannot be purchased. See [Bundle Visibility](https://partner.steamgames.com/doc//store/application/bundles#visibilitylimits) above for details.  
  

  * **Q. Can Steam Bundles be purchased as a gift for a friend?**  
A. Yes. At checkout, users can choose between buying the bundle for their own account, or as a gift for a friend, similar to individual games or DLCs.   
  

  * **Q. Can I request keys for a Steam Bundle?**  
A. Steam Bundles do not have the ability to have keys associated with them. If you need keys that grant users multiple products, you'll need to use a key-only package for those contents. Please contact Valve if you need that package created.  
  

  * **Q. Where can I track unit and revenue sales for my bundles?**  
A. The revenue and units for sales of a bundle are currently just included in the sales indicated for each individual product sold (by package). So, if Game A and Game B were sold together in a bundle, the sale would appear as 1 unit of Game A and 1 unit of Game B. The CSV from the Sales & Activations Reports portal will also indicate if a package sale was recorded as being sold in a bundle.


