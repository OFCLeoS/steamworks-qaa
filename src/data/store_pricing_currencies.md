---
source: https://partner.steamgames.com/doc/store/pricing/currencies
timestamp: 2026-12-08
title: store_pricing_currencies.md
---

Supported Currencies
[Steamworks Documentation](https://partner.steamgames.com/doc/) > [Store Presence](https://partner.steamgames.com/doc/store) > [Pricing](https://partner.steamgames.com/doc/store/pricing) > [Supported Currencies](https://partner.steamgames.com/doc/store/pricing/currencies)
The currencies listed as "live" below are currently available to customers on Steam. Currencies listed without being Live are ones where we collect prices and plan to release at some point in the future. Only live currencies will be used on the store and may be used for microtransactions.  
  
In countries where we don't have the native currency available, prices are presented and charged in US dollars, except for countries geographically located within Europe where the Euro is used instead.
##  Region Groups
In areas where Steam does not support local pricing, you may still offer a different, usually discounted, USD price.  
  
**USD_CIS**  
We recommend a discounted USD price in the Commonwealth of Independent States and affiliated countries where we don't have local pricing. This is presented as "USD_CIS" in the pricing tools. These countries are: Armenia, Azerbaijan, Belarus, Georgia, Kyrgyzstan, Moldova, Tajikistan, Turkmenistan, and Uzbekistan.  
  
**USD_LATAM**  
We also recommend a discounted USD price for several LATAM countries where we don't have local pricing. This is presented as "USD_LATAM" in the pricing tools. These countries are: Belize, El Salvador, Guatemala, Honduras, Nicaragua, Panama, Argentina, Bolivia, Ecuador, Guyana, Paraguay, Suriname, and Venezuela.  
  
**USD_MENA**  
We also recommend a discounted USD price for several Middle East and North Africa countries and territories where we don't have local pricing. This is presented as "USD_MENA" in the pricing tools. These countries are: Bahrain, Egypt, Iraq, Jordan, Lebanon, Oman, Palestine, Turkey, Yemen, Algeria, Libya, Morocco, Tunisia, and Sudan.  
  
**USD_SASIA**  
We also recommend a discounted USD price for several South Asian countries where we don't have local pricing. This is presented as "USD_SASIA" in the pricing tools. These countries are: Bangladesh, Bhutan, Nepal, Pakistan, and Sri Lanka.  
  
  
  
Unless otherwise noted:  

  * Amount can result in a partial "dollar" value (e.g. 150 cents for $1.50).  

  * Amount entered into the partner site or sent to the [ISteamMicroTxn/InitTxn](https://partner.steamgames.com/doc/webapi/ISteamMicroTxn#InitTxn) API must be expressed using the hundredths value ("cents", "pence", etc.) of the selected currency ("dollar", "pound", etc.).

  
  
  
| Currency  | Live  | Description  |  
| --- | --- | --- |  
| AED  | Yes  | United Arab Emirates Dirham, reported in fils  |  
| AUD  | Yes  | Australian Dollars, reported in cents  |  
| BRL  | Yes  | Brazilian Reals, reported in centavos  |  
| CAD  | Yes  | Canadian Dollars, reported in cents  |  
| CHF  | Yes  | Swiss Francs, reported in centime  |  
| CLP  | Yes  | Chilean Peso, reported in centavos. Must be charged in increments of 100 centavos (e.g. 1000, not 1050).  |  
| CNY  | Yes  | Chinese Renminbi (yuan), reported in fēn  |  
| COP  | Yes  | Colombian Peso, reported in centavos. Must be charged in increments of 100 centavos (e.g. 1000, not 1050).  |  
| CRC  | Yes  | Costa Rican Colón, reported in céntimos. Must be charged in increments of 500 céntimos (e.g. 1000, not 1050 or 700).  |  
| EUR  | Yes  | European Union Euro, reported in eurocents  |  
| GBP  | Yes  | United Kingdom Pound, reported in pence  |  
| HKD  | Yes  | Hong Kong Dollar, reported in sin  |  
| ILS  | Yes  | Israeli New Shekel, reported in agorot  |  
| IDR  | Yes  | Indonesian Rupiah, reported in sen. Must be charged in increments of 100 sen (e.g. 1000, not 1050).  |  
| INR  | Yes  | Indian Rupee, reported in paise. Must be charged in increments of 100 paise (e.g. 1000, not 1050).  |  
| JPY  | Yes  | Japanese Yen, reported in sen. Must be charged in increments of 100 sen (e.g. 1000, not 1050).  |  
| KRW  | Yes  | South Korean Won, reported in jeon. Must be charged in increments of 1000 jeon (e.g. 2000, not 1599 or 1600).  |  
| KWD  | Yes  | Kuwaiti Dinar, reported in hundredths of a Dinar  |  
| KZT  | Yes  | Kazakhstani Tenge, reported in tïın. Must be charged in increments of 100 tïın (e.g. 1000, not 1050).  |  
| MXN  | Yes  | Mexican Peso, reported in centavos  |  
| MYR  | Yes  | Malaysian Ringgit, reported in sen  |  
| NOK  | Yes  | Norwegian Krone, reported in Øre  |  
| NZD  | Yes  | New Zealand Dollar, reported in cents  |  
| PEN  | Yes  | Peruvian Sol, reported in céntimos  |  
| PHP  | Yes  | Philippine Peso, reported in centavos  |  
| PLN  | Yes  | Polish Złoty, reported in grosz  |  
| QAR  | Yes  | Qatari Riyal, reported in dirham  |  
| RUB  | Yes  | Russian Rouble, reported in kopeks  |  
| SAR  | Yes  | Saudi Riyal, reported in halalah  |  
| SGD  | Yes  | Singapore Dollar, reported in cents  |  
| THB  | Yes  | Thai Baht, reported in satang  |  
| TWD  | Yes  | New Taiwan Dollar, reported in fēn. Must be charged in increments of 100 fēn (e.g. 1000, not 1050).  |  
| UAH  | Yes  | Ukrainian Hryvnia, reported in kopiykas. Must be charged in increments of 100 kopiykas (e.g. 1000, not 1050).  |  
| USD  | Yes  | United States Dollar, reported in cents  |  
| UYU  | Yes  | Uruguayan Peso, reported in centesimos. Must be charged in increments of 100 centesimos (e.g. 1000, not 1050)  |  
| VND  | Yes  | Vietnamese Dong, reported in xu. Must be charged in increments of 50000 xu (e.g. 50000, not 45000 or 50050).  |  
| ZAR  | Yes  | South African Rand, reported in cents  |  
##  Appendix A: ECurrency Values
These are the currency values that can be provided to methods in the [IInventoryService](https://partner.steamgames.com/doc/webapi/IInventoryService) and [IEconMarketService](https://partner.steamgames.com/doc/webapi/IEconMarketService)Web APIs. Legacy values that are no longer supported are indicated with a strikethrough.  
  

  * `1` - USD / United States Dollar  

  * `2` - GBP / United Kingdom Pound  

  * `3` - EUR / European Union Euro  

  * `4` - CHF / Swiss Francs  

  * `5` - RUB / Russian Rouble  

  * `6` - PLN / Polish Złoty  

  * `7` - BRL / Brazilian Reals  

  * `8` - JPY / Japanese Yen  

  * `9` - NOK / Norwegian Krone  

  * `10` - IDR / Indonesian Rupiah  

  * `11` - MYR / Malaysian Ringgit  

  * `12` - PHP / Philippine Peso  

  * `13` - SGD / Singapore Dollar  

  * `14` - THB / Thai Baht  

  * `15` - VND / Vietnamese Dong  

  * `16` - KRW / South Korean Won  

  * `17` - TRY / Turkish Lira  

  * `18` - UAH / Ukrainian Hryvnia  

  * `19` - MXN / Mexican Peso  

  * `20` - CAD / Canadian Dollars  

  * `21` - AUD / Australian Dollars  

  * `22` - NZD / New Zealand Dollar  

  * `23` - CNY / Chinese Renminbi (yuan)  

  * `24` - INR / Indian Rupee  

  * `25` - CLP / Chilean Peso  

  * `26` - PEN / Peruvian Sol  

  * `27` - COP / Colombian Peso  

  * `28` - ZAR / South African Rand  

  * `29` - HKD / Hong Kong Dollar  

  * `30` - TWD / New Taiwan Dollar  

  * `31` - SAR / Saudi Riyal  

  * `32` - AED / United Arab Emirates Dirham  

  * `33` - SEK / Swedish Krona  

  * `34` - ARS / Argentine Peso  

  * `35` - ILS / Israeli New Shekel  

  * `36` - BYN / Belarusian Ruble  

  * `37` - KZT / Kazakhstani Tenge  

  * `38` - KWD / Kuwaiti Dinar  

  * `39` - QAR / Qatari Riyal  

  * `40` - CRC / Costa Rican Colón  

  * `41` - UYU / Uruguayan Peso  

  * `42` - BGN / Bulgarian Lev  

  * `43` - HRK / Croatian Kuna  

  * `44` - CZK / Czech Koruna  

  * `45` - DKK / Danish Krone  

  * `46` - HUF / Hungarian Forint  

  * `47` - RON / Romanian Leu

  
  

