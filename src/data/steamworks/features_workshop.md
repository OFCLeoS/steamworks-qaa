---
source: https://partner.steamgames.com/doc/features/workshop
timestamp: 2026-12-08
title: features_workshop.md
---

Steam Workshop
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Features](https://partner.steamgames.com/doc/features) > [Steam Workshop](https://partner.steamgames.com/doc/features/workshop)
![](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/SteamWorkshop.gif)
##### In Brief
Steam Workshop is a place for your fans and community members to participate in the creation of content for your game.
##### Level of integration
Fairly advanced, but depends on your usage. You'll need to create an upload path in your game or separate tool. Plus, either hand-integrating content into your game or making your game load downloaded mods from disc.
##  Overview
The Steam Workshop is designed as a place for your fans and community members to participate in the creation of content for your game. The form of this creation by community members can vary depending on the nature of the game and what kind of control you wish to have over the content in your game.  
  
This page is intended as an overview of the Steam Workshop and the different models available. For technical details on implementing Steam Workshop with your title, please see the [Steam Workshop Implementation Guide](https://partner.steamgames.com/doc/features/workshop/implementation).
#### Video: Introduction to User Generated Content and the Steam Workshop.
<https://www.youtube.com/watch?v=SRyUpR4qOxU>
#### Video: UGC and Workshop in ARK: Survival Evolved
Here's a talk given by Jeremy Stieglitz of Studio Wildcard at Steam Dev Days 2016 on how leveraging User Generated Content via the Steam Workshop has helped foster a long and pro-active community for their title ARK: Survival Evolved. And some of the technical and design steps they took to make it happen.  
<https://www.youtube.com/watch?v=faweKXUTKgQ>
##  Workshop Branding Guidelines
You are welcome to use Steam Workshop branding when promoting your Workshop. [Click here](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/SteamWorkshopAssets.zip) to download Workshop branding assets. For more information about general Steam branding, refer to the [Steam Branding Guidelines](https://partner.steamgames.com/doc/marketing/branding).
##  Workshop Types
There are two main types of Steam Workshop integration options available. Each has benefits and trade-offs, so you should think carefully about which option makes the most sense for your product.
##  Ready-to-use Workshop
Anyone can upload content and players can download content without any curation. This is best suited for supporting a larger number of items, mods, or maps in your game, that are either simple or complex in nature. You will likely need to do more work ahead of time to make an appropriate editor or validation tool to make sure that authored content will function properly in your game. Authors of these items will be able to update their content any time.  
  
Additionally, you will need to think about how your workshop can be implemented in a way that makes it harder for bad actors to ship malicious or unsafe content. You'll want to keep the Best Practices guide below handy, and think about whether or not an approval system makes sense for your game.  
  
For more details, security best practices, and integration guide:  
[Learn More](https://partner.steamgames.com/doc/features/workshop/readytouse)
##  Curated Workshop
This is best suited to maintaining tighter control over the items that are added and made available in your game, but requires work and an update to add each item to your game. This is typically better for smaller and less complex pieces of content such as weapons, hats, or other accessory items. If these items are sold, a persistent item storage service (such as [Steam Inventory Service](https://partner.steamgames.com/doc/features/inventory)) must be used to keep track of which users have authority to equip items in-game, and a store must be built in-game to sell items. Pricing is controlled by the developer.  
  
For more details, best practices, and integration guide:  
[Learn More](https://partner.steamgames.com/doc/features/workshop/curated)
##  Announcing and Launching
##  Necessary Marketing Materials
To prepare your Workshop for launch, you'll need to supply the following items:  

  * **Workshop Header Image** - This image is intended to give a recognizable feel of your product to the home page. We have a Photoshop template for this [here](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/Workshop_header_template.psd). This should use some recognizable artwork from your game as well as your game logo. Please leave some neutral space on the right side for a brief title and sentence about how your product makes use of the Steam Workshop.  

  * **Brief Description** - You should write up a title and one or two lines of text about how your application uses the Steam Workshop. This will help set customer expectations about what they might find and how they might use your tools.  

  * **Documentation for your tools** - if you already have documentation on your website or a wiki that helps users get started with your tools, please enter in the URL on the Workshop configuration page for your app. Otherwise, you may want to consider creating a Steam Guide for your game to introduce new users to the tools used to create content for your Workshop.


##  Launch Announcement & Timing
When you launch your Workshop integration, it may be a great opportunity to run a discount on your product to capitalize on the additional buzz of the new Workshop and to get a bunch of new players to use the Workshop. You can configure your own discount to run in conjunction with your Workshop launch. For more details, please see the [Discounting](https://partner.steamgames.com/doc/marketing/discounts) documentation.  
  
Additionally, you can use an Update Visibility Round to get front-page visibility for your game to promote your new Workshop and sale (if you are running one). For more information on Visibility Rounds, please see [Visibility on Steam](https://partner.steamgames.com/doc/marketing/visibility) documentation.  
  
With a broad announcement of Workshop as a marketing tool, we find it helpful for potential customers if there is some amount of content already available in the Workshop for your game. It gives new customers a deeper sense of what your game is, and also shows an active and engaged user base. It also gives existing customers something actionable to do right away, and shows content creators what kinds of things they can create for your Workshop. At the very least, one item will need to be published in your Workshop for your game to appear at all in the list on the front page of the Steam Workshop.  
  
There are a couple ways to accomplish this:  

  1. It is possible to run a closed beta and invite some number of users in if you’d like to test with a small group and generate content quietly before launch. More information on running betas can be found in the next topic below.  

  2. Or, you could opt to create a few items internally as a demonstration of what can be done with your tools.


##  Running a private beta
Steam and the Steam Workshop makes it easy to run a private beta to allow a group of early testers to use your new tools and test the integration with the Workshop. This is a great way to get feedback on the flow of generating content and publishing and also to potentially launching your Workshop with a collection of items ready for fans to check out.  
  
There are two parts to running a Workshop beta:  

  1. **Beta of your game (via Steam)** - The first step is to create an updated build of your game and set it as a beta in Steam. This enables Steam to deliver a separate version of your game that customers have to opt in to and can be optionally password protected.  

  2. **Beta of your Workshop (via Group)** - You can set up a group in the Steam Community and use membership in that group to gate access to the Steam Workshop. Or, you can simply open access to all customers that own your application.  

    1. Create a Steam Community group to use for testing. You might want to leave it private if you plan to restrict access to only people you want to select.  

    2. Get the Steam ID from that group. From your group, click "Edit Group Profile" and find the "ID" at the top of that page (ex: 2667495)  

    3. In the Steamworks admin for your game, under the "Workshop" tab, click "General", then set the Visibility State to "Developers & Testers". You will be prompted to enter that ID. Publish your changes.  
![workshopvisibilitystate.PNG](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/workshopvisibilitystate.PNG)


##  Technical Implementation
For technical details on implementing Steam Workshop with your title, please see the [Steam Workshop Implementation Guide](https://partner.steamgames.com/doc/features/workshop/implementation).
##  Frequently Asked Questions
**Q. Can uploads be made from a game or tool via Family Sharing?**  
A. No, uploading to the Steam Workshop cannot be done by a user that has a temporary license for the game or tool that does the uploading. This means users cannot upload content if they only own your game via Family Sharing or via another temporary license such as a Free Weekend.
