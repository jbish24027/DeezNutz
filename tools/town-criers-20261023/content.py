import json, sys
Q = {"WR":"000009:towncriers.esp","Sol":"00003D:towncriers.esp","Wh":"00008D:towncriers.esp","Rif":"00029F:towncriers.esp"}
HOLIDAY = ("0127E0:Holidays.esp","EqualTo","1")
STALL   = ("000846:RovanMarketStall.esp","GreaterThanOrEqualTo","1")
# city -> list of (topic, condition|None, [variantA(2 lines), variantB(2 lines)])
C = {}
C["WR"] = [
 ("Fair", None, [["Hear ye, Whiterun! The Wanderer's Fair has pitched its tents on the plains west of the city, past the western watchtower.","Games, music, strange goods and stranger folk. Jarl Balgruuf bids you enjoy it, and keep your purse close."],
                 ["Travelers from every corner of Tamriel gather at the Wanderer's Fair, out on the tundra along the Rorikstead road.","Bring your coin and your appetite. The guards remind you: no brawling at the fairgrounds, or you'll sleep it off in the Dragonsreach cells."]]),
 ("Holiday", HOLIDAY, [["Citizens of Whiterun! Today is a day of festival. The Jarl bids you set down your work and celebrate with your neighbors.","The temple of Kynareth and the Bannered Mare both welcome merrymakers. Mind the mead, and mind each other."],
                       ["A holiday is upon us! Bunting hangs in the Plains District and the bards are tuning their lutes.","Jarl Balgruuf wishes every household in Whiterun a day of joy and plenty."]]),
 ("MageTowers", None, [["A warning from Dragonsreach: the old towers of the Mages Guild still stand abandoned across Skyrim, wards and all.","Farengar Secret-Fire asks that any spell tomes or staves found there be shown to the court wizard before they are sold."],
                       ["Hunters report lights in the abandoned mage towers near Ivarstead and in the Morthal marsh. Nothing good lives there now.","Adventurers who enter do so at their own risk. The Jarl will not send guards to fetch out the foolish."]]),
 ("Watchtowers", None, [["Travelers, take heed! Dark watchtowers have risen along the roads of the hold, and they are not manned by the Jarl's guard.","Bones and worse have been found at their feet. Do not seek shelter in them after nightfall."],
                        ["The Jarl's guard reminds all who travel the roads: the black towers you pass are not safe havens.","Keep to the road, keep to daylight, and report any banners flying from those towers to the nearest patrol."]]),
 ("Stall", STALL, [["A new market stall has opened its shutters in the city. Fresh goods, fair prices, and a merchant with an honest face.","Stop by before the best wares are gone. The Jarl welcomes every honest trader to Whiterun."],
                   ["Hear this! A new trader has set up a stall in Whiterun. Belethor is said to be most displeased.","Competition is good for the purse, say the Jarl's stewards. Go and see what the newcomer is selling."]]),
 ("Bruma", None, [["Word from the south! The Pale Pass is open and the road to Bruma, in Cyrodiil, is clear of snow.","Merchants and pilgrims may cross the border again. The Jarl reminds you that Imperial law applies beyond the pass."],
                  ["Caravans bound for Bruma leave by the Pale Pass road beyond Helgen. Travel in company, for the mountains are no place for a lone wanderer.","The County of Bruma welcomes Skyrim's traders. Bring furs and bring mead, and come home with Cyrodilic silver."]]),
]
C["Sol"] = [
 ("Fair", None, [["Citizens of Solitude! The Wanderer's Fair has made camp on the Whiterun plains, by the western road.","A long journey, but the Jarl's court assures you it is worth every mile. Music, feasting and marvels from across the Empire."],
                 ["Merchants from the Imperial City and beyond are trading at the Wanderer's Fair outside Whiterun.","Jarl Elisif encourages every family of means to visit. Solitude's good name travels with you."]]),
 ("Holiday", HOLIDAY, [["Hear ye, hear ye! Today is a festival day across Haafingar. The Blue Palace bids you celebrate in good order.","The Winking Skeever pours for all comers tonight. Drink to the Empire, and drink to the memory of High King Torygg."],
                       ["A holiday is upon us! Lanterns light the streets of Solitude and the Bards College will play until the late hours.","Jarl Elisif wishes her people a day of rest and gladness. The guard asks only that you keep the peace."]]),
 ("Gallery", None, [["Citizens! The Dragonborn Gallery, right here in Solitude, stands open to all who would see the treasures of Tamriel's past.","Curator Auryen Morellus invites every visitor to walk its halls. Admission is free. Donations are gratefully received."],
                    ["Explorers! The Dragonborn Gallery pays handsomely for relics, armor and artifacts of the ages.","Found something in a ruin? Bring it to the museum on the hill, not to a pawnbroker. Let Solitude keep history where it belongs."]]),
 ("Bards", None, [["The Bards College is accepting new students! Headmaster Viarmo invites any with a voice or a steady hand to apply.","Lodging and lessons are provided. Learn the lute, the drum and the flute, and carry the songs of Skyrim wherever you go."],
                  ["Hear this! The halls of the Bards College have been restored, with instruments of ages past on display for all to admire.","The Burning of King Olaf draws near, and the College needs voices. Come and audition. The Jarl herself may be listening."]]),
 ("Watchtowers", None, [["Travelers on the roads of Haafingar, take heed! The dark towers along the way are no work of the Legion.","The guard has found remains at their feet. Pass them by, and report any lights seen there to the nearest patrol."],
                        ["The Legion reminds all travelers: shelter in the inns of the hold, never in the black watchtowers by the roadside.","They are haunts for bandits and worse. The Jarl's patrols will clear them in due course."]]),
 ("Stall", STALL, [["A new stall has opened in the market! Fresh goods, honest prices, and a merchant with a ready smile.","Jarl Elisif welcomes every lawful trader to Solitude. Go and see what the newcomer has brought."],
                   ["Hear this! A traveling merchant has set up shop in the city. The established traders are said to be grumbling.","Competition keeps prices fair, says the Jarl's steward. Visit the new stall before the best wares are gone."]]),
 ("Bruma", None, [["News from the south! The Pale Pass is open and Bruma, in the heart of the Empire, welcomes Skyrim's traders.","The road is patrolled by the Legion on both sides of the border. Travel with confidence, and with your papers in order."],
                  ["Caravans bound for Cyrodiil gather on the Pale Pass road beyond Helgen. Furs, mead and steel fetch fine prices in Bruma.","The Empire is one realm from Solitude to the Imperial City. Trade freely and return with tales of the south."]]),
]
C["Wh"] = [
 ("Fair", None, [["Sons and daughters of Windhelm! The Wanderer's Fair has pitched its tents on the Whiterun plains, by the western road.","Foreign goods and foreign tongues, but the mead is good and the games are honest. Go, if the road takes you west."],
                 ["The Wanderer's Fair trades outside Whiterun this season. Ulfric's court has no quarrel with honest merriment.","Remember who you are when you drink with Imperials. A Nord stands tall at any fair."]]),
 ("Holiday", HOLIDAY, [["People of Windhelm! Today is a day of festival. Candlehearth Hall opens its doors to all true sons and daughters of Skyrim.","Jarl Ulfric bids you feast and remember the old ways. Talos watches over this city."],
                       ["Hear me, Windhelm! A holiday is upon us, as our ancestors kept it long before the Empire came.","Raise a horn to Talos and to the Stormcloaks who guard our walls. The guard asks for peace in the streets tonight."]]),
 ("MageTowers", None, [["Word from the Palace of the Kings: the abandoned towers of the old Mages Guild still stand across Skyrim, full of elven trickery.","Any Nord who finds staves or tomes there should bring them to Wuunferth before some Thalmor agent does."],
                       ["Hunters speak of strange lights in the old wizard towers of the Rift and the marshes of Hjaalmarch.","Leave the mage ruins to the mages. Ulfric needs his people whole, not cursed."]]),
 ("Watchtowers", None, [["Travelers of Eastmarch, take heed! Dark towers have risen by the roads, and no Stormcloak mans them.","Bones lie at their feet. Do not shelter there after dark. Report any banners seen on them to the guard."],
                        ["The Jarl's men remind all who travel: the black watchtowers by the road are bandit roosts, not refuges.","Keep to the road, keep your axe close, and make for the nearest inn before nightfall."]]),
 ("Stall", STALL, [["A new stall has opened in the market! A trader with fresh goods and fair prices.","Jarl Ulfric welcomes every honest merchant to Windhelm. Go and see what the newcomer sells."],
                   ["Hear this! A traveling merchant has set up a stall in the city. The old traders of the market are muttering.","Competition sharpens a trader's manners, says the Jarl's steward. Visit the new stall while the wares last."]]),
 ("Bruma", None, [["Word from the south: the Pale Pass is open and the road to Bruma in Cyrodiil is clear.","The Jarl reminds you that Imperial law waits beyond the mountains. Trade if you must, but trust no Legion officer."],
                  ["Caravans leave for Bruma by the Pale Pass road. Furs and mead sell well to the southerners.","Go for the coin, not the company. Come home to Windhelm with silver and your pride intact."]]),
 ("Gallery", None, [["A museum in Solitude, the Dragonborn Gallery, is buying relics of Skyrim's past. Nord relics, in an Imperial city.","If you find the arms of our ancestors in a barrow, think twice before you sell them south. Still, the coin is said to be good."],
                    ["Hear this! The Dragonborn Gallery in Solitude displays treasures from every age of Tamriel.","Even Ulfric's court admits the curator honors the old heroes. Visit, if the Imperial roads do not trouble you."]]),
]
C["Rif"] = [
 ("Fair", None, [["People of Riften! The Wanderer's Fair has pitched its tents on the Whiterun plains, by the western road.","Music, games and goods from every corner of Tamriel. The Jarl bids you enjoy it, and the guard bids you watch your purse."],
                 ["Travelers gather at the Wanderer's Fair outside Whiterun this season. Worth the long road, they say.","Black-Briar mead is sold at the fair. Maven Black-Briar wishes it known that imitations will not be tolerated."]]),
 ("Holiday", HOLIDAY, [["Citizens of Riften! Today is a festival day. Jarl Laila bids you set aside your troubles and celebrate.","The Bee and Barb pours for all comers. The temple of Mara welcomes those who prefer prayer to ale."],
                       ["A holiday is upon us! Lanterns hang over the canal and the market is dressed in bunting.","The guard reminds you: festival or not, pickpockets will be arrested. Keep your coin where you can feel it."]]),
 ("MageTowers", None, [["A warning from Mistveil Keep: the abandoned towers of the old Mages Guild still stand, one in a valley near Ivarstead.","Wylandriah asks that any spell tomes or staves found there be brought to her before they reach the market."],
                       ["Hunters report lights in the old wizard tower beneath the Throat of the World. Nothing good lives there now.","Adventurers enter at their own risk. The Jarl will pay no ransom for anyone cursed in a dead mage's study."]]),
 ("Gallery", None, [["Hear this! The Dragonborn Gallery in Solitude opens its halls to all who love the old stories of Tamriel.","Relics, armor and wonders from every age, gathered under one roof. The curator welcomes the curious."],
                    ["Adventurers of the Rift! The Dragonborn Gallery in Solitude pays good coin for relics of Skyrim's past.","Found something old in a barrow? Don't sell it to a fence. Take it to the museum and see it displayed with honor."]]),
 ("Bards", None, [["The Bards College in Solitude is accepting new students! Any with a voice or a steady hand may apply.","Lodging and lessons provided. Learn the lute, the drum and the flute. The Rift could use a few more songs."],
                  ["Hear this! The halls of the Bards College have been restored, with instruments of ages past on display.","The Burning of King Olaf draws near and the College needs voices. If you can sing, Solitude wants you."]]),
 ("Stall", STALL, [["A new stall has opened in the market! Fresh goods, fair prices, and a merchant who hasn't yet learned to fear Maven.","Jarl Laila welcomes every honest trader to Riften. Go and see what the newcomer sells."],
                   ["Hear this! A traveling merchant has set up a stall in the city. The market traders are grumbling.","Competition keeps prices fair, says the Jarl's steward. Visit the new stall before the best wares are gone."]]),
 ("Bruma", None, [["News from the south! The Pale Pass is open and the road to Bruma in Cyrodiil is clear of snow.","Merchants and pilgrims may cross the border again. Imperial law applies beyond the pass, so mind your manners."],
                  ["Caravans bound for Bruma gather on the Pale Pass road beyond Helgen. Travel in company, for the mountains are no place to be alone.","The County of Bruma welcomes Skyrim's traders. Furs and mead go south; silver comes north."]]),
]
def resp(n, text):
    return {"type":"DialogResponse","sets":[{"path":"Emotion","value":"Neutral"},{"path":"EmotionValue","value":"50"},{"path":"ResponseNumber","value":str(n)},{"path":"Flags","value":"UseEmotionAnimation"},{"path":"Text","value":text}]}
def cond_random():
    return {"type":"ConditionFloat","sets":[{"path":"CompareOperator","value":"LessThan"},{"path":"ComparisonValue","value":"50"},{"path":"Data","compose":{"type":"GetRandomPercentConditionData","sets":[{"path":"RunOnType","value":"Subject"}]}}]}
def cond_global(g, op, v):
    return {"type":"ConditionFloat","sets":[{"path":"CompareOperator","value":op},{"path":"ComparisonValue","value":v},{"path":"Data","compose":{"type":"GetGlobalValueConditionData","sets":[{"path":"RunOnType","value":"Subject"},{"path":"Global","value":g}]}}]}
def action(t, idx, ph, **k):
    sets=[{"path":"Type","value":t},{"path":"ActorID","value":"0"},{"path":"Index","value":str(idx)},{"path":"StartPhase","value":str(ph)},{"path":"EndPhase","value":str(ph)}]
    for p,v in k.items(): sets.append({"path":p,"value":v} if p!="Packages" else {"path":"Packages","verb":"Add","value":v})
    return {"type":"SceneAction","sets":sets}
records=[]; manifest=[]
for city, items in C.items():
    for topic, cond, variants in items:
        if city=="WR" and topic=="Gallery": continue
        base=f"Authoria_TC_{city}_{topic}"
        records.append({"record_type":"DialogTopic","editorid":base+"_Topic","ops":[{"field_path":"Quest","value":Q[city]},{"field_path":"Category","value":"Scene"},{"field_path":"Subtype","value":"Scene"},{"field_path":"Priority","value":"50"}]})
        for vi,(lines) in enumerate(variants):
            eid=base+("_A" if vi==0 else "_B")
            ops=[]
            if vi==0: ops.append({"field_path":"Conditions","op":"Add","compose":cond_random()})
            else: ops.append({"field_path":"PreviousDialog","value":"@"+base+"_A"})
            ops.append({"field_path":"Responses","op":"Add","composes":[resp(i+1,t) for i,t in enumerate(lines)]})
            records.append({"record_type":"DialogResponses","editorid":eid,"parent":base+"_Topic","ops":ops})
            manifest.append({"city":city,"topic":topic,"info_editorid":eid,"lines":lines})
        sops=[{"field_path":"Quest","value":Q[city]},{"field_path":"LastActionIndex","value":"6"},
              {"field_path":"Actors","op":"Add","compose":{"type":"SceneActor","sets":[{"path":"ID","value":"0"},{"path":"Flags","value":"0"},{"path":"BehaviorFlags","value":"DeathEnd, CombatEnd, DialoguePause"}]}},
              {"field_path":"Phases","op":"Add","composes":[{"type":"ScenePhase","sets":[{"path":"EditorWidth","value":"200"}]}]*3},
              {"field_path":"Actions","op":"Add","composes":[
                  action("Dialog",1,2,Topic="@"+base+"_Topic",HeadtrackActorID="-1",LoopingMax="10",LoopingMin="1",Emotion="Neutral",EmotionValue="0"),
                  action("Package",3,2,Packages="00000E:towncriers.esp"),
                  action("Package",4,0,Packages="0006B7:towncriers.esp"),
                  action("Package",5,1,Packages="0006B8:towncriers.esp"),
                  action("Timer",6,1,TimerSeconds="6")]}]
        if cond: sops.append({"field_path":"Conditions","op":"Add","compose":cond_global(*cond)})
        records.append({"record_type":"Scene","editorid":base,"ops":sops})
json.dump(records, open(sys.argv[1],"w",encoding="utf-8"), indent=1, ensure_ascii=False)
json.dump(manifest, open(sys.argv[2],"w",encoding="utf-8"), indent=1, ensure_ascii=False)
print("records",len(records),"scenes",sum(1 for r in records if r["record_type"]=="Scene"),"infos",len(manifest),"lines",sum(len(m["lines"]) for m in manifest))
