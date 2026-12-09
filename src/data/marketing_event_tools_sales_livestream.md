---
source: https://partner.steamgames.com/doc/marketing/event_tools/sales/livestream
timestamp: 2026-12-08
title: marketing_event_tools_sales_livestream.md
---

Sale Page Tools - Livestreaming (Broadcasting)
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Sales and Marketing](https://partner.steamgames.com/doc/marketing) > [Events and Announcements Tools](https://partner.steamgames.com/doc/marketing/event_tools) > [Sale Page Tools](https://partner.steamgames.com/doc/marketing/event_tools/sales) > [Sale Page Tools - Livestreaming (Broadcasting)](https://partner.steamgames.com/doc/marketing/event_tools/sales/livestream)
See [Sales Landing Page Editor](https://partner.steamgames.com/doc/marketing/event_tools/sales/tools) documentation for more on setting up sale page.  
  
--  
  
Any sale page can support livestreaming, either from the games included on the sale page, or from specific Steam accounts added to an approval list. Note that Steam generally uses the terms "Livestream" and "Broadcast" interchangeably.  
  
For more information on setting up a livestream itself, please see [Steam Broadcast Documentation](https://partner.steamgames.com/doc/store/broadcast)  
  
  
![broadcasting](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/broadcasting)
##  Enabling Broadcasts
By default, broadcasting is disabled on sale landing pages, but can easily be enabled by switching to the "Broadcasting" tab and ticking the "on" option.  
  
This Broadcast tab enables you to approve and prioritize specific Steam accounts for their livestreams to appear first in your broadcast section on your page.
##  Configuring Location of Broadcast Player
By default, broadcasts will appear at the very top of your sale page. But you can add a 'broadcast' type section to your page (further instructions below) to display livestreams in a specific spot on your page (if, for example, you wish to show more information above the broadcast player). This 'broadcast' type section will automatically include livestreams from games that are part of your sale and from specific accounts that you approve.
##  Displaying Multiple Livestreams
When a sale page has more than one active livestream, the player will change format to show a list of available streams on the left of the video player. It will default to show the small capsule for the game being broadcasted and then show a screenshot from the live broadcast when the user hovers over it. This allows Steam customers to quickly browse through available live broadcasts.  
  
![live_stream_widget.png](https://shared.fastly.steamstatic.com/community_assets/images/steamworks_docs/english/live_stream_widget.png)
##  Prioritization order
When a person visits your sale page, the Broadcast player will choose a livestream to show based on the following logic:  

  1. Broadcasts from Steam accounts explicitly added on the "Broadcast" tab and set to priority "Primary"  

  2. Broadcasts from either of these sources:  

     * Steam accounts explicitly added on the "Broadcast" tab and set to priority "Featured"  

     * Broadcasts who have a current live slot in the Event Schedule widget (if a schedule widget is included in the sales events) are treated as equal to "Featured" above [Learn more about the event schedule sale section.](https://partner.steamgames.com/doc/marketing/event_tools/sales/sections#schedule)
  3. Broadcasts from Steam accounts explicitly added on the "Broadcast" tab and set to priority "Default"  

  4. Broadcasts from either of these sources:  

     * Broadcasts from Steam accounts explicitly added on the "Broadcast" tab and set to priority "General"  

     * Any Official Broadcast associated with a game featured on the Sale page.

  
If there are two or more broadcasts in any of the prioritization buckets, then Steam randomly picks one from within the prioritization bucket. This at least provides a fair distribution of viewers.  
  
The capsules are presented in descending order by priority bucket and by viewer count within each priority bucket.  

