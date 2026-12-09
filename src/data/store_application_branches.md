---
source: https://partner.steamgames.com/doc/store/application/branches
timestamp: 2026-12-08
title: store_application_branches.md
---

Branches (Betas)
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Store Presence](https://partner.steamgames.com/doc/store) > [Applications](https://partner.steamgames.com/doc/store/application) > [Branches (Betas)](https://partner.steamgames.com/doc/store/application/branches)
Branches, also known as Betas, are specific builds of your application that you have made available publicly or privately through Steam.  
  
Branches are managed from the [Builds](https://partner.steamgames.com/apps/builds) page in App Admin of Steamworks. **Available app branches** lists all of the branches you have created, plus the default branch.  
  
![RimWorld_BranchManagement.jpg](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/RimWorld_BranchManagement.jpg)  
  
You can create a new branch using the appropriately named "Create new app branch" button. When creating a branch, you just need to give it a meaningful name without any spaces. When users are selecting from the beta menu for your game, this will be the name they see, along with the description. If a password is specified they will be required to put in the password before they have access to the branch, including its name.  
  
To switch to a custom branch in the Steam client, right-click on the game from the library page and select "Properties". In the properties window select the **Game Versions & Betas** tab on the left.  
Your beta should be listed in the right pane.  
  
![rimworld_new_branch_exmpl.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/rimworld_new_branch_exmpl.png)  
  
As soon as a tester or customer has selected the branch, the Steam client will start downloading the branch, replacing their currently installed branch.  
  
One a player is opted in to any branch other than "default/none," Steam will show some UI next to the play button indicating the selected branch.  
  
![CurrentBetaExample.jpg](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/CurrentBetaExample.jpg)
##  Default Branch
The default branch is the version of your game delivered to your customers on Steam. Prior to release, this is the version that your testers will download by default. Once your game is live, there is nothing special you need to do to deliver your default build to your customers.  
  
**NOTE:** When uploading your content you can not set the build live on the default branch automatically. You must do that manually in App Admin.
##  Adding a new Branch
You can create additional branches of your title to meet your varying requirements. The most common use of a beta branch is for testing.  
Example if your title is currently live on Steam:  

  * You need to fix some issues that you're seeing pop up in [Error Reporting](https://partner.steamgames.com/doc/features/error_reporting), but you need a means of testing your fixes before updating the game for your customers.  

  * You are not shipping any new content, so you don't mind if customers want to opt-in to your beta and play the version you are working on.  

  * Here are the steps to set that up:  

    * Create a new branch in the Builds tab of your App Admin  

    * Using the ContentBuilder tools in the Steamworks SDK, upload the build you wish to use for testing  

    * Refresh your App Admin page and the latest build should appear at the top of the list labeled **Showing last 50 builds:**  

    * Select the branch from the "Set build live for branch..." dropdown menu.  

    * Click on the "Preview Change" button for the build you selected.  

    * Click on "Set Build Live Now" to immediately make your branch available in Steam. 


##  Switching Branches from within your game
Steam has a set of APIs that lets a game tell Steam to switch the user to a particular beta branch. This can be found in the ISteamApp documentation here: <https://partner.steamgames.com/doc/api/ISteamApps>  

  1. [GetCurrentBetaName](https://partner.steamgames.com/doc/api/ISteamApps#GetCurrentBetaName)  

  2. [GetNumBetas](https://partner.steamgames.com/doc/api/ISteamApps#GetNumBetas)  

  3. [GetBetaInfo](https://partner.steamgames.com/doc/api/ISteamApps#GetBetaInfo)  

  4. [SetActiveBeta](https://partner.steamgames.com/doc/api/ISteamApps#SetActiveBeta)

  
For some example use cases where you may want to use these APIs, please see our blog post: [New: Steam APIs For Switching Game Versions & Beta Branches](https://store.steampowered.com/news/group/4145017/view/4547039255696769966)
