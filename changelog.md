### 2026-12-16

- `/user inventory` now remembers the last used configuration. (ayahiya)
- Remove unused `/events` and `/roles events` commands.
- In `adventure` improve item dropping logic. No longer the smaller takable fractions are kept;
    instead the entries are ordered based on various factors and then are tried to be taken in that order.
- In `adventure` when picking up a larger body part which is too heavy to fully carry,
    allocate enough resources for it to be butchered and process it in the next action.
    This resource allocations can cause other items to be dropped pre-emptively.
- `adventure-action-notification` now may display multiple actions at once.
- Add a new `Human village` location. (For testing only.)

### 2026-12-01

- Fix `remind-me` deletion did not work (ops). (hotfixed) (pichu0357)
- `remind-me` deletion now pops up a form (except if delayed). (hotfixed) (pichu0357)
- Add Touhou character `Hijiri Myouren`. (dark_myon)
- Add Touhou character `Namazu`. (dark_myon)
- Some Touhou characters' names and alike have been updated.
- Rename `/remind-me after` to `/remind-me after-relative`, add a new `/remind-me after` command that accepts duration
    as a single parameter. (This was actually planned initially, I just forgot about it.) (chaos3326)
- Adventure action notification now includes the used / total inventory, energy and time. (ayahiya)
- "I don't want notifs" button now is displayed only once for each notification, then never again.
    This feature is called `Notification acknowledgments`.
    Some disabled by default notification do not support this feature and are always omitting the button.
- Viewing your `/accessibility` settings is now done with `/accessibility list`.
    Other viewing commands have been removed.
- `Notification acknowledgments` is now visible when using `/accessibility list`.
- Add new `/accessibility notification-acknowledgments-re` command ("reset" did not fully fit).

- Touhou characters are now stored in an internal data base (`koakuma_db_v0`) instead of being hardcoded.
    The data base engine also got a LOT of updates.
- Add a new `/touhou-management` command, allowing touhou characters to be modified & added without editing code.
    (testers only)
- Touhou characters are now identified by their `id` and not as their `system_name`,
    allowing them to be stored on a more compact way.
- `accessibility` and `user-settings-management` (and a part of `user_settings`) have been merged together.
    Their commands now mirror each other.
- `/user-settings-management` now includes managing `preferred-touhou-characters`. (owner only)
- `touhou_character_preference` plugin and table have been merged into `user_settings`
    (new name is `user_settings_core`).
- `Notification acknowledgments` is now visible when using `/user-settings-management`. (owner only)
- Add a new `/user-settings-management notification-acknowledgments-re` command. (owner only)
- Many affected commands by the changes that used embeds previously, have been updated to use text / components instead.

### 2026-11-04

- Fix components sent by `satori logging` were not responding.
- Fix users were not cached on start up (Since around September).
- Add new `/remind-me` command. (chaos3326)

### 2026-10-20

- Fix `adventure goal` triggered 1 step after intended due to bad ordering in logic. (ayahiya)
- Add `Refresh` button(s) to `/market-place` sub-command outputs. (billforchip)
- Add `View adventure (detailed)` button to `adventure action notification`. (ayahiya)
- Fix `payed` -> `paid`. (nishida_satono)
- Remove `/vocaloid` command.
- Make `shutdown` a slash command (owner only).
- Make `execute` a message context command (owner only).

- Balance quests (chaos3326):
    - Satori - Sweets - Credibility 20 -> 40
    - Rumia - Sweets - Credibility 20 -> 40
    - Tewi - Rice -> Credibility 60 -> 80, Balance 26000 -> 25000, Dango 3 -> 6
    - Remilia - Flandre wing - Balance 138000 -> 69000

### 2026-09-30

- Adventure done notification now instead of providing an option for the user to view the details about the adventure
    itself, shows most of them by default. (ayahiya)
- `/adventure depart` now supports defining the `goal` of the adventure. (ayahiya)
- How weights are displayed are now standardized, always choosing a shorter version if available.
- `adventure-action-notification` now shows total loot as well if the action did loot any. (ayahiya)
- Fix `/mod kick` did never show orin easter on kicks. (Since the command has been updated).
- `adventure`-s now can be viewed in detailed mode. (ayahiya)

- Add new items:
    - Sunflower

- Add new quests:
    - Koishi - Broom (chaos3326)

### 2026-09-08

- Add `/elin-calculate-piety-bonuses` command. (Support guild only)
- Fix `Marisa - Flykiller Amanita` quest was shadowed by `Marisa - Ramen`. (chaos3326)

### 2026-08-23

- Fix `/top-list` was stuck on page 1. (pichu0357)
- `market-place finalisation` notification's `Claim` option redirected not to the intended message.
- Remove `status` and `/paranoia` commands.
- `/roll` now accepts more advanced patterns, like `2d7+2` (chaos3326)
- `/roll` now shows the rolled dices. (2vio2vieevie)
- `/roll` now has a new luck and re-roll options.
- Add new `adventure-action-notification`. It is disabled by default. (ayahiya)
- Fix `/adventure view option:previous` did not actually shown the previous adventure.
- Do not apply credibility penalty if a quest is abandoned within 30 minutes. (yumeirusynthesis)
- Make `linked quest details`'s summary line highlight (bolds) only the missing requirements.

- Update tooltip:
    - `rice` item now tells where it is found.

- Add new items:
    - Ramen
    - Pen

- Add new item groups:
    - Full human body

- Add new quests:
    - Aya - Human corpse full (simplyarandomcross)
    - Youmu - Ramen (simplyarandomcross)
    - Youmu - Dango & Tea leaves
    - Koishi - Pen (simplyarandomcross)
    - Nitori - Human bone
    - Parsee - Ribbon bow
    - Mystia - Human bone (simplyarandomcross)
    - Flandre - Plushie bear
    - Marisa - Ramen (2vio2vieevie)

- Balance quests:
    - Satori - Pudding -> Reward balance 1000 -> 0; Reward tea leaves 5 -> 16.

### 2026-08-09

- Fix `/adventure depart` duration limit check error message failed to be built (since previous update).
- `/market-place inbox` now has a new `Claim all on page` option.
- `market-place finalisation` notifications now come with a `Claim` option.
- `/adventure cancel` and other cancellation options now allow the user to select cancellation mode if multiple one is
    available. Add new `After` cancellation mode. (chaos3326)
- Fix `/mod` and `/self-mod` command could fail to send forms if a user or/and the guild had long names. (fardan0986)
- Rewrite `/top-list` command. The old heart top-list is now `/top-list heart`.
- Add a new `/top-list credibility` command. (chaos3326)

- Balance quests:
    - Tewi - Rice -> Rank D -> C; Reward credibility 10 -> 60.

### 2026-08-02

- Rewrite `/mod` and `/self-mod` commands.
- `/mod` commands now do check for the user's actual permissions and for the received one, since that is affected
    by specific guild settings that nobody likes. (alpha_514)
- Make `/mod` command select the client with the highest position and permissions to execute the action. (2vio2vieevie)
- Make `/mod` command to select clients with shared guilds to deliver notification.
- Remove `/mod regret-un-ban` and `/mod regret-un-kick`, Add `/mod invites-disable` and `/mod invites-enable`.
  
- Fix `/market-place own-offers` always showing the first page. (pichu0357)
- Fix typo on `mystia - fat` quest. (.wakasagihime)

- Add new quests:
    - Tewi - Rice (chaos3326)
    - Rumia - Sweets (2vio2vieevie)

### 2026-07-02

- Fix `automation welcome` tried to use a wrong client to welcome if the welcome style had preferred client configured.
    Due to checking permissions for the the wrong client when deciding to switch it up, 
  always resulting in a wrong decision. (yumeirusynthesis)
- Fix `automation farewell` had the same issue as `automation welcome`.
- Add new `/adventure butcher` command.

- Add new items:
    - Human muscle
    - Human eye
    - Human brain
    - Human lung
    - Human heart
    - Human liver
    - Human intestines
    - Human tripe
    - Human pancreas
    - Human spleen
    - Human kidney
    - Human blood
    - Human cartilage
    - Human fat
    - Human hair
    - Human nail
    - Human nervous tissue
    - Human skin
    - Human bone
    - Human tooth
    - Human ear
    - Human tongue
    - Human hand
    - Human arm
    - Human foot
    - Human leg
    - Human skull
    - Human digestive organs
    - Human internals
    - Human torso
    - Human body
    - Human body bottom half
    - Human body top half
    - Human body chewed
    - Rice
    - Liver sausage
    - Blood sausage
    - Meat sausage

- Add new item groups:
    - Liver sausage meat
    - Blood sausage meat
    - Meat sausage meat
    - Boiled sausage

- Balance adventure locations & targets:
    - Misty lake - foraging -> Angelroot chance 60% -> 57%.
    - Misty lake - foraging -> Human bone (~1% chance)
    - Misty lake - foraging -> Human skull (~0.05% chance)
    - Misty lake - foraging -> Human various parts (~0.03% chance)
    - Ruins - foraging -> Human arm / leg (~0.07% chance)
    - Ruins - foraging -> Human body chewed (~0.06 chance; do not scale)

- Add new adventure locations & targets:
    - Youkai forest - firewood -> Firewood (~60%), Mushrooms (~5.9%), Bishophat (2.3%), Various body parts (~2%).
    - Human village outskirts - Gardening (rice)

- Add new quests:
    - Rumia - Liver sausage
    - Rumia - Blood sausage
    - Rumia - Meat sausage
    - Orin - Fishing rod
    - Sakuya - Boiled sausage
    - Alice - Skin (aspecialguest)
    - Mystia - Meat
    - Mystia - Fat
    - Patchouli - Eye (aspecialguest)
    - Koishi - Brain (simplyarandomcross)
    - Nina - Skull
    - Reimu - Ear
    - Mystia - Rice

### 2026-05-30

- Fix `market-place-item-finalisation` notification message confused the seller and the purchaser. (Since last update.)
   (2vio2vieevie)
- Fix `adventure-recovery-over` were being triggered repeatedly. (Since last update.) (2vio2vieevie)
- Fix `user-stats` were failing to be saved for the first time. (Since last update.)
- Fix `adventure-recovery-over` reminder notification reminding scheduling triggered when the user had `waifu-by-waifu`
    notification enabled instead of the intended `adventure-recovery-over`. (Since last update.)
- Fix `adventure-recovery-over` notification date time was set after it was saved, so commonly it did not trigger.
- Fix `/todo edit`, `/todo list` navigation not showing, `/todo list` not supporting query by rewriting the whole
    command.
- Fix `/guild quest-baord` could be accessed through other means in guilds where the bot is not in. (chaos3326)
- Add missing touhou character `Unzan`.
- `/color` command is now available when user installed.
- Add **72** new images to `/stare`.
- Add **5** new images to `/fluff`.
- Add **7** new images to `/kon`.
- Add **7** new images to `/kiss`.
- Add **17** new images to `/handhold`.
- Add **8** new images to `/hug`.
- Add **4** new images to `/feed`.
- Add **6** new images to `/pat`.
- Add **1** new images to `/lick`.
- Add touhou pool for `/bite` command with **5** images.
- Add touhou pool for `/bully` command with **18** images.
- Add touhou pool for `/cry` command with **8** images.
- Add touhou pool for `/happy` command with **104** images.
- Add touhou pool for `/murder` command with **22** images.
- Add touhou pool for `/nom` command with **15** images.
- Add touhou pool for `/wave` command with **9** images.
- Add touhou pool for `/poke` command with **9** images.
- Add touhou pool for `/wink` command with **24** images.
- Add touhou pool for `/smug` command with **7** images.
- Add touhou pool for `/blush` command with **30** images.
- Add new `/carry` command with **26** images.
- Add new `/moon` command with **20** images.
- Un-list `cringe`, `cuddle`, `dance`, `glomp`, `highfive`, `kick`, `slap`, `smile`, `yeet`
  commands since they are no longer available.

- Add new quests:
    - Flandre - Ribbon bow (2vio2vieevie)
    - Remilia - Ribbon bow (2vio2vieevie)
    - Koishi - Pudding (yumeirusynthesis)
    - Satori - Pudding (yumeirusynthesis)
    - Remilia - Flandre wing (2vio2vieevie)

- Add new items:
    - Pudding
    - Tea leaves

- Add new item groups:
    - Sweets

### 2026-05-09

- Fix `/snipe` force define sticker size, due to Discord now resizing stickers to a really small size,
    when size is omitted. This made them be displayed in small and adding them in really bad quality.
- Fix `/quest board` quest details' possession count reset the counter if there was a `0` times possessed requirement.
    This affected quests only with more than 1 requirement.
- Fix `/quest board` quest detail's quest completion did not respect overflow.
- Fix `/market-place` successful biddings now mentions to claim the items within 7 days. (2vio2vieevie)
- Fix `/quest board`'s `complete` feature did not reset the quest's state if it was previously completed,
    requiring the user to submit less resources on continuous completions.
    (Since overflow was respected.) (yumeirusynthesis)
- Fix `/quest board` `accept` allowed over-accepting quests. (Since previous update.) (2vio2vieevie)
- Fix action commands, such as `/hug` fail to respond when they are trying to use a `waifu.pics` pool; The api is down.
- `/user quests` and `/guild quest-board` now displays credibility requirements.
- Add new notifications: `adventure-recovery-over`, `market-place-item-finalisation`.
- Add a new `/user-settings-management` command; owner only.
- Add new option to toggle features: `market-place-inbox`, part of `/user-settings-management`. (ayahiya)

### 2026-04-17

- Fix `/relationships info listing-mode:Legacy` preferred secondary relationships coming first instead of primary ones.
    (chaos3326)
- Fix `/adventure view` displayed finished adventures as active. (ayahiya)
- `/adventure view` (and other commands) now display loot weight next to the amount. (ayahiya)
- When resetting an over-submitted quest, the overflow is kept.
- Fix `/snipe add` tried to use `role select` in private channels, which turned out to be disallowed.
- Add new `complete` button under `/quest board` quest views.
    The button is hidden if you cannot execute the action for the quest for any reason.
    This new option allows completing quests from zero, directly from the quest details.
    It not only bypasses accepting and submission completely, but also does not require you to have a free quest spot.
    Currently limited for quests requiring the submission of exact items only.
    The amount times you possess the requirements is displayed in quest details.
    In confirmation, one may define how much times they wish to complete the quest;
    defaults to the maximal allowed amount.

- Add new items:
    - Dango

- Balance adventure locations & targets:
    - Hakugyokurou mansion - gardening -> Tree pruning chance weight 2 -> 1 (-17% chance).

### 2026-04-03

- Fix submitting multiple items at once could fail submission due to the length of items the user owns changing.
- Fix `/ds rules` failed to switch between options.
- Fix `/guild in-guild-emoji-stats` and other expression tracking commands were cached incorrectly making them not
    being updated even after `timeout` duration of time.

- `/daily` now ignores `unkown interaction` errors when trying to send a new image.
    Retry logic with normal message create also added.
- `/accessibility character-preference remove`. now ignores `unknown interaction` errors
    when auto completing an assigned character's name.
- `/touhou-character` now ignores `unkown interaction` errors when trying to send a new image.
    Retry logic with normal message edit also added.
- Action commands, such as `/bite` now handles `unknown message` errors.
- `/sex` now ignores `gateway timeout` status code.

- Add `/user inspect-equipment`.
- `item group`-s now have their own information, meaning now an information button appears next to them in linked quest
    `requirement select`.
- Linked quest details now will always direct you to `requirement select` view, since now `item group`-s also have
    information views. (Item categories still do not have such an option.)
- Quest board quests now also allow (again) to view requirement information.
    Implemented to match how linked quests do it.
- `/adventure view` now offers an option to either view the `current` (previous behaviour), the `previous` or
    `current or previous` (new default) adventure.
- Improve `/user quests` ordering by also taking quest expiration into account.

- Balance adventure locations & targets:
    - Magic forest - Collect firewood

- Balance quests:
    - Mystia - Firewood -> Reward credibility 10 -> 20.


### 2026-03-11

- Fix `chiruno-sunny-kiss-0000` image is present twice. (yumeirusynthesis)
- Fix `inventory` and `movement` modifiers were rendered as is, without normalisation and unit.
- `/market-place` minimal bid changed to `2%` or `20`, pick higher. The previous value just felt too low.
- `/market-place` now sets finalisation to be at least 6 hours from "now" upon bidding to avoid campers sniping
    everything.
- Add `large_variant_set` to blacklisted touhou tags. (opecuted)
- Add item groups.

- Rework quests:
    - Now they can have multiple requirements and rewards. Any of them can also be omitted.
    - Expiration / duration / submission amounts are now encoded as requirements.
    - Balance / credibility are now encoded as rewards.
    - User interface updated to display the new features properly.
    - Add new options allowing to select exactly where and what you want to submit.

- Add many new options for quest generations:
    - item group requirement
    - item category requirement
    - choice requirement (weightable, select one option)
    - expiration requirement (not duration based)
    - fix credibility reward
    - item exact reward
    - fix item exact reward

- Add new quests:
    - Koishi - knife (yumeirusynthesis)
    - Eirin - Angelroot & bishophat (2vio2vieevie)
    - Reimu - Banquet (chaos3326)
    - Suika - Sake (2vio2vieevie)
    - Mystia - firewood

- Add new items:
    - Twigs
    - Bough
    - Log
    - Bamboo
    - Cut wood
    - Sake

- Balance adventure locations & targets:
    - Human village vineyards - gardening -> Add grape pruning action.
    - Hakugyokurou mansion - gardening -> Add tree pruning action.

- Balance quests:
    - Mystia - Bamboo shoot -> Reward balance 1100 -> 900.
    - Mystia - Devilcart oyster -> 1 in 1 chance to appear -> 1 in 2 chance to appear.
    - Sakuya - Devilcart oyster -> Duration range 50 - 100 % -> 67 - 133 %.
    - Sakuya - Fishing rod -> Reward credibility 10 -> 45 (fixed).
    - Tewi - Bishophat -> Rank C -> E.
    - Kokoro - Scissors -> Reward credibility 10 -> 270 (fixed).
    - Koishi - Ruler -> Reward credibility 10 -> 250 (fixed).
    - Yukari - Ruler -> Reward credibility 10 -> 250 (fixed).
    - Yuuka - Straw hat -> Reward credibility 10 -> 240 (fixed).

- Balance items:
    - Bamboo shoot -> value 107 -> 88, weight 640 -> 525 (around 18% decrease).

### 2026-02-15

- Fix completability rendering of active quests, was different from other sections.
- Fix `/automation welcome`, the welcoming logic was not updated to handle the new `creator` / image logic.
- Fix self targetable action commands, such as `/pocky-kiss` did not produce self target output when self targeted.
- Fix single & multi touhou character completion could yield to different 1st result. (yumeirusynthesis)
- Add low health or energy adventure auto cancellation rule. (yumeirusynthesis)
- Add loot lost once adventure auto cancellation rule. (yumeirusynthesis)
- Update `/oj` command (1 card updated, 13 new cards added, 1 new character added).
- Update touhou character auto completion's first step from `start matching, select first` to
    `match anywhere anyhow, select closest to start`. Second step, `typo match, select best` unchanged.
    If the suggestion order is less relevant as before, we can work on it.

### 2026-01-31

- Fix stepping adventures failed, due to after live patching it, forgot to revert the code. (ayahiya)
- Fix allocation removal using wrong allocation feature id to calculate data size. (huhbuh)
- Fix accepting relationship modified something else instead of the user's balance by half the amount.
  (Since around 2 months) (huhbuh)
- Relationship requests now instead of reducing the user's hearts, allocates them instead.
- Relationship requests now integrate with `/user allocations`.
- Integrate the `/proposal` command into `/relationships`. `/proposal reject`, `/proposal cancel`, `/proposal cancel`
    were fully removed, now they can be executed through the UI of `/relationships proposal-list-incoming`,
    `/relationships proposal-list-incoming` commands.
- Fix `/mod` & `/self-mod` commands not using the users local names / avatars every time.
- Fix `/self-mod mute` failing to respond.
- Fix group image handler aggregating multiple ones, always reported that it does not supports weight mapping.
    making `preferred-image-source` to be ignored`. (ayahiya)
- Fix typos and working in frog description. (huhbuh)
- Fix `/market-place inbox` always displayed page 1.
- Add a new image to `/automation welcome`'s `nue` style. (fariz_12134)
- Fix `/accessibility character-preference` commands having the same description. (aspecialguest)
- Linked quest description now also shows how much times the quest has been and can be completed. (ayahiya)
- Fix `emoji` and `sticker` stat commands' `order` parameter having wrong name and description.
- Remove old `/sticker` command, now there are alternatives available. (Support guild only.)
- Allow creating relationship towards users who are already related to you.
- `/relationship info` now allows choosing rendering method.

- Add new quests:
    - Nina - Strawberry

- Add new items:
    - Broom
    - Hand fan
    - Parasol
    - Gothic attire
    - Hiking set
    - Kimono

- Balance adventure locations & targets:
    - Moriya shrine - Foraging -> Add Broom Mythical drop
    - Hakugyokurou mansion - Gardening -> Add Hand fan as mythical drop.
    - Hakugyokurou mansion - Gardening -> Add Parasol fan as mythical drop.
    - Ruins - Foraging -> Add Gothic attire as mythical drop.
    - Misty lake - Foraging -> Add Hiking set as mythical drop.
    - Eientei mansion - Gardening -> Add Kimono mythical drop.


### 2026-01-01

- Fix Alice - Angelroot quest asked for Flykiller amanita.
- Fix Alice - Angelroot quest wording. (2vio2vieevie)
- Fix applying multiplier to item count was done twice. (Since last update.) (chaos3326)
- Item submission did not check whether the quest is completed, allowing it to be completed over limit. (remi495)
- Fix typo in `/action` parameter description. (ayahiya)
- Forbid stats going to negative and handle more related edge cases.
- `/user stats` now allows the user to display their secondary stats as well.
- `/user equipment` output's format updated.
- Add `/user inspect-item` command.
- Fix race conditions around adventure depart to avoid multi-departing.
- `/user allocations` now displays `/market-place` entries as well.
- Fix a rare crash in `/ds` when it tries to fallback edit a message that was fallback created.
- Improve wording in quest view to do not imply that a quest can be done `1 + n` times, but only `n` times. (ayahiya)
- Improve `ascii` command outputs. Especially the coloured ones.
- Add new `/market-place sell`, `/market-place offers`, `/market-place inbox`, `/market-place view` commands.

### 2025-12-14

- Fix `/guild quest-board` not responding. (Since last update) (huhbuh)
- Fix `/game_21` failing to display bet too low error message. (Since last update)
- Fix `/snipe` trying to display unicode emoji's image. (Since 2025-11-09)
- Fix relationship break up notification could display negative value even tho the user balance is not modified by
    such. (1cyn1)
- Fix relationship break up success response could display negative values even tho the user balances were not
    modified by such.
- Fix `/heart-event` not tracking who clicked when user limiting is disabled. (2vio2vieevie)
- Rewrite `/shop upgrade-stats` to allow the user to upgrade multiple stats at once.
- Rewrite all `/shop` commands, now they use confirmation form and show the output to everyone.
- Allow loot options to scale chance and / or amount as required.
- Scale loot amount when generating amount instead after.
    This not only improves distribution but also removes some loss due to rounding 1 less time.
- Guilds now may offer higher level quests with reduced chance (half as much by each additional rank).
- Guilds now have in average 0.5 more quests, starting with 3 at rank G.
- Users now may accept quests one level higher as them (completing these quests will not yield higher credibility).
- Adventure rank names beyond `S+` now get additional `+` for each level.
- Rework adventure rank up notification. (huhbuh)
- `/adventure depart` wont suggest and allow locations that the user cannot get quests for. (huhbuh)
- Update unique item name format from: `object of whom` to `whom's object`.
- Add `nue` style to `/automation welcome`. (fariz_12134, akashiarvin)
- Fix typo in readme. (pichu0357)
- Fix `/snipe` close not working. (braindead_monke)
- Add `/guild in-guild-emoji-stats`, `/guild of-guild-emoji-stats`, `/guild in-guild-sticker-stats`,
    `/guild of-guild-sticker-stats` commands.
- Fix `heart` generator stopped working. (Since last update)

- Add **44** new images to `/hug`.
- Add **7** new images to `/pat`.
- Add **2** new images to `/lick`.
- Add **3** new images to `/fluff`.
- Add **144** new images to `/stare`.
- Add **11** new images to `/peg`.
- Add **29** new images to `/handhold`.
- Add **6** new images to `/feed`.
- Add **2** new images to `/pocky`.
- Add **17** new images to `/kiss`.
- Add **5** new images to `/lap_sleep`.

- Balance quests:
    - Tewi - Bishophat -> Rank D -> C (+1), duration 14 days -> 21 days.
    - Sakuya - Blueberry -> rank F -> D (+2).
    - Mystia - Peach -> rank G -> E (+2).
    - Sakuya - Fishing rod -> rank D -> C (+1).
    - Sakuya - Strawberry -> rank F -> G (+1).
    - Koishi - Bishophat -> rank D -> G (-3), duration 3 days -> 7 days, weight 240 -> 200, reward balance 700 -> 1400.
    - Koishi - Angelroot -> rank D -> E (-1).

- Add new items:
    - Kitchen knife
    - Poking knife
    - Aching affection's Heart-piercer (thfan_yumeiru)

- Add new quests:
    - Alice - Angelroot (2vio2vieevie)

- Balance items:
    - Corpse voyager's Roguish dress -> Double base stat bonuses.

- Balance adventure locations & targets:
    - Moriya shrine - Foraging -> Add Kitchen knife Mythical drop (thfan_yumeiru)
    - Moriya shrine - Foraging -> Add Poking knife Mythical drop (thfan_yumeiru)

### 2025-11-28

- Fix `Kokoro - Scissor` quest could require more items than intended. (huhbuh)
- Fix wording `Mystia - Bamboo shoot`. (huhbuh)
- Fix wording in `Scissors` description. (huhbuh)
- Fix `Ruler` item giving stats wrongly.
- Fix `/snipe message` failing if the message has nothing to snipe in it. (Since last update)
- Fix bamboo foraging bamboo action was not foraging type. (chaos3326)
- Fix adventure cancellation while departing returned the user instantly.
- Add a new `ip_range_detector` cli command.
- Fix `/guild info` did not use the user's local names.
- Fix `/heart-event` command, and remove `/daily-event`.
- Rewrite `/guild info` command & add a new `boost perks` option.
- Add new `/user allocations` command.
- Allow the user to participate in multiple games at once.
- Rewrite `/user inventory` command & now it includes a `refresh button`.
- Rewrite `/user discard-item` command & now it includes the item's emoji if available.

- Add new items:
    - Plushie bear (2vio2vieevie)
    - King's new clothes (remi495)
    - Maid dress (remi495)
    - Elegant dress of the Chief maid
    - Torn out wing of the Unknown oven
    - Bunny suit (remi495)
    - Electrostatical discharge protective coat (remi495)
    - Big braids of the Hell cat
    - Fiery chariot of the Red eyed kasha
    - Roguish dress of the Corpse voyager


- Balance quests:
    - Koishi - Garlic -> Reward Balance 22000 -> 6500.
    - Alice - Flykiller Amanita -> Reward balance 1000 -> 1300, requirement 700 grams -> 3 count. (remi495)
    - Yuuka - Straw hat -> Duration 14 days -> 28 days.
    - Koishi - Ruler -> Duration 14 days -> 28 days.
    - Kokoro - Scissor -> Duration 14 days -> 28 days.
    - Sakuya - Fishing rod -> Duration 7 days -> 14 days.
    - Yukari - Ruler -> Duration 7 days -> 14 days.

- Balance adventure locations & targets:
    - Human village vineyards - gardening (all) -> Add scissors as mythical loot.
    - Ruins - foraging -> Increase bishophat chance 1 in 80 -> 1 in 40.
    - Ruins - foraging -> Add ribbon bow mythical loot.
    - Ruins - foraging -> Add plushie bear mythical loot.

### 2025-11-09

- Fix `Junko - Angleroot` quest not showing up.
- Fix `/guild quest-board`'s `View my quests` redirected to the same page index instead of `0`. (2vio2vieevie)
- Fix `/nsfwbooru` did not handle static tags. (chaos3326)
- Include abandon penalty in abandon confirmation form. (chaos3326)
- Include abandon penalty in abandon success response. (2vio2vieevie)
- Decrease abandon penalty depending on quest completion state. (chaos3326)
- Include repeatability in quest details view. (pichu0357)
- Some quests are now mutually exclusive, and will not show up in the same quest board.
- Some quests are now not guaranteed to be part of the quest board generation.
- Improve Renes discord stream notification by also considering the activity's own large icon in selection. (AH only)
- Add `orange-juice-achievement-parse` message context command. (KW only)  
- The snipe commands have been completely reworked. Now it allows adding emojis, stickers, soundboard sounds to other
    guilds, and to remove ones from other guilds as well. Add a new `/snipe add` sub-command.

- Add new items:
    - Ribbon bow
    - Straw hat
    - Ruler
    - Bamboo shoot (chaos3326)

- Add new quests:
    - Koishi - Angelroot
    - Kokoro - Scissors
    - Koishi - Bishophat
    - Koishi - Ruler
    - Yukari - Ruler
    - Yuuka - Straw hat
    - Koishi - Garlic
    - Mystia - Bamboo shoot

- Add new location & target:
    - Magic forest - Foraging. (chaos3326)

- Balance adventure locations & targets:
    - Bamboo forest - foraging -> Increase Bishophat chance (5% -> 10%). Decrease bishophat scale time from 300s -> 20s.
        Mushroom pool now has 15% to be selected. Add a new bamboo shoot pool with 85% chance.
    - Human village outskirts - gardening (all) -> Add straw hat as mythical loot.
    - Human village vineyards - gardening (all) -> Add straw hat as epic loot.

- Balance items:
    - Frog -> Value 46 -> 69, weight 24 -> 48 grams.
    - Scarlet onion -> Value 19 -> 23.

- Balance quests:
    - Sakuya - Strawberry -> Reward balance 2500 -> 2300.
    - Mystia - Peach -> Required items 20 -> 30. Reward balance 800 -> 2400.
    - Sakuya - Blueberry -> Reward balance 1050 -> 1350, credibility 10 -> 20.
    - Mystia - Devilcart -> Reward balance 4600 -> 2300.
    - Sakuya - Devilcart -> Reward balance 4000 -> 2000.
    - Sakuya - Bluefrankish -> Reward balance 15000 -> 16000, duration 7 -> 10 days, credibility 40 -> 50.
    - Mystia - Carrot -> Reward balance 800 -> 2700.
    - Chiruno - Frog -> Required amount 10 -> 20 (but decrease range), reward balance 1150 -> 3400.
    - Dai - Frog -> Required amount 40 -> 50 (but decrease range), reward balance 3700 -> 6900.
    - Tewi - Bishophat -> Level 3 -> 4, duration 10 -> 14 days.
    - Mystia - Garlic -> Repeatability 3 -> 1.
    - Mystia - Scarlet onion -> Reward balance 1700 -> 1800.


### 2025-10-28

- Fix credibility was rewarded at the location were the quest was completed at instead of where the quest was from.
- Fix setting preferred image source and preferred client could fail to respond (since last update).
- Fix `/todo edit` not responding. (Since september).
- When abandoning a `linked quest` and the quest is still alive, prompt confirmation form. (superior_mac)
- Make `/user quests` display expires quests with a red `Details` button.
- Make `/adventure depart` confirmation a form, so people do not forget to confirm it.
- Make `linked quest details`'s abandon button always red. (2vio2vieevie)
- When cancelling an `adventure`, prompt a confirmation form.
- Fix `/user quests` producing components with same `custom_id`,
    when displaying the "same" completed quests belonging to different guilds. (chaos3326)
- Make `/user quests` allow repeating quests of other guilds.
- Fix naming inconsistency in `Hakugyokurou mansion`. (huhbuh)
- Use equal distribution random number generation for action choosing and for loot generation.
- Users get an additional quest slot 1 rank earlier.
- Guilds get an additional quest slot every 2nd rank (excluding 0).
- `/guild quest-board` now generates a quest for each level as available.
- Fix a typo in Dai - Frog quest. (huhbuh)
- Improve Renes discord stream notification. (AH only)
- Add new `filter-ip-logs` cli command.
- When completing a quest, it was not updated in the database.

- Balance adventure locations & targets:
    - Bamboo forest - foraging -> Decrease Devilcart chance (80% - 60%). Increase Flykiller chance (10% - 20%),
        Increase Bishophat chance (2.5% -> 5%).

- Balance quests:
    - Tewi - Bishophat -> Increase given credibility (10 -> 20). Decrease requirements (2000g -> 1000g).
    - Sakuya - Bluefrankish -> Increase given credibility (20 -> 40).
    - Marisa - Flykiller -> Increase given credibility (20 -> 30).

### 2025-10-16

- Make xox available when user installed. (2vio2vieevie)
- Remove client switching when using `/action`.
- Fix a typo in ruin strawberry adventure. (chaos3326)
- Modify how optional random loots are chosen to be given out to be more aligned with the predetermined chances.
- Include `embedded` status in satori logging.
- Update `/accessibility character-preference` commands outputs.
- Fix a typo in Sakuya - Fishing rod quest. (huhbuh)
- Fix wording in Chiruno - frog quest. (superior_mac)
- Fix a typo in `/pocky-kiss`'s description. (huhbuh)
- Fix a typo in `/glomp`'s description. (huhbuh)
- Fix `Hecatia`'s name was not ordered as intended. (aspecialguest)
- Add a new `/imaginary-friend text-wall` command. (chaos3326)
- Fix reaction copying snapshots failed.

- Add new `/automation reaction-role new` and `/automation reaction-role list` commands.
    This automation allows the administrators of the guild to give out roles to users who react on
    selected messages with selected emojis.
    Each reaction emoji can be configured to give up to 25 and take up to 25 roles.
    If the reaction emoji is removed the process is reversed.
    A role cannot be taken and given by the same automation.

- Revamp how quests work under the hood:
    - Quests practically now give out at least 10 times the credibility as previously.
        Harder long term quests give more.
    - When completing a lower ranked quest apply a diminishing returns formula instead of a flat reduction.
    - Require 16 times more credibility to rank up.
    - Each quest has a limit how much times they can be completed. This amount in shown at various places.

- Revamp `/guild quest-board`:
    - Use gray button for quests higher rank than what the user can accept.
    - Use gray buttons for quests that the user finished completion count times (so can no longer accept).
    - Use green buttons for quests that the user currently has accepted.
    - Show how much times a user completed the quest.
    - Accept button in quest details is now disabled if the user cannot accept the quest because it is either higher
        rank or if it cannot be repeated anymore.

- Revamp `/user quests`:
    - Also show the already completed quests before quest reset.
    - Use green buttons for active quests, blue for repeatable ones and gray for the ones that cannot be repeated.
          (The quest be from the current guild.)
    - Prompt the user to repeat the quest upon completion. (The quest be from the current guild.)
    - Display level up on quest completion. (\_goobootor\_)

- Balance items:
    - Fishing rod -> use percent fishing instead of flat
    - Strawberry -> reduce size and value by around 20%.
    - Garlic -> reduce size and value by around 20%.
    - Peach -> increase value by around 33%.
    - Carrot -> increase value by around 33%.
    - Scarlet onion -> increase value by around 33%.
    - Blueberries -> increase value by around 33%.

- Balance adventure locations & targets:
    - Moriya shrine - foraging -> reduce blueberries yield by around 20%.
    - Bamboo forest - foraging -> reduce likeliness of Scissors from 1 in 200 to 1 in 800.
    - Misty lake - foraging -> reduce likeliness of fishing rod from 1 in 100 to 1 in 400.
    - Misty lake - foraging -> reduce likeliness of frog from 4 in 5 to 3 in 5.
    - Human village outskirts - gardening (all) -> add a new rare frog loot.
    - Eientei mansion - gardening (all) -> add a new rare frog loot.
    - Bamboo forest - foraging -> now may drop bishophat (uncommon).
    - Ruins - foraging -> now may drop bishophat (uncommon).
    - Misty lake - foraging -> now may drop angelroot (uncommon).

- Balance quests:
    - Sakuya - Bluefrankish -> Reduce requirement range 100-400 -> 100-250%. Increase reward balance scaling 1x -> 1.5x.
    - Sakuya - Blueberries -> increase reward balance by around 33%.
    - Mystia - Garlic -> change base from requiring 10 amount to 1 kg. Increase reward balance 17%.
    - Mystia - Peach -> increase reward balance by around 33%.
    - Mystia - Carrot -> increase reward balance by around 33%.
    - Mystia - Scarlet onion -> increase reward balance by around 33%.

- Add new quests:
    - Dai - Frog
    - Junko - Angelroot
    - Tewi - Bishophat

### 2025-09-20

- Fix `status` command failed to respond (since last update).
- Fix `status` used the user's global name instead of the local.
- `/shop buy-relationship-slot ` responses are now shown to everyone.
- Fix `/guild info field: all` failed to respond if the guild had over 20 boosters.
- Update default auto cancellation rule to cancel if left inventory is < 1kg instead of < 10%.
- Improve adventure return notification to include until when the user is recovering. (2vio2vieevie)
- Improve adventure depart failure message if the user is currently on recovery to include until when the user is
    recovering. (2vio2vieevie)
- Fix `/user inventory`'s arrows were not arrows.
- Fix `/user quests` and `/guild quest-board` showing items emoji & name is different order than other commands.
- Fix `/guild quest-board` failed to render if there was over 1 page to show.
- Fix `/user quests` failed to render if there was over 1 page to show.
- Update the `/guild quest-board` and `/user quests` commands' outputs with navigation components.
- Add `cross target` renderer for `upload-action-assets` cli command.
- Add `Medi` alias to `Medicine Melancholy`.
- Add `Dai` alias to `Daiyousei`.
- Add touhou pool to `/handhold` with **70** images. (cursedflandre)
- Add **46** images to `/hug`.
- Add **5** images to `/lap-sleep`.
- Add **3** images to `/pat`.
- Add **19** images to `/kiss`.
- Add **1** images to `/pocky-kiss`.
- Add **2** images to `/lick`.
- Add **2** images to `/feed`.
- Add **13** images to `/stare`.
- Fix typo in `Flykiller amanita` item's name.
- Fix typo in `/format-time now` command's description. (14.3thprojectshrinemaiden.)
- Fix `/accessibility preference-settings set-preferred-client` failing to respond. (Since 2 updates ago.)
- Fix `snipe` failing to snipe stickers part of the snapshot.
- Fix `Carrot` item description not accurately telling where it can be found. (pichu0357)
- `/sex` now has `25%` increased rarity chance if the user has a specific role, wink wink. (aishasan19)
- Fix `/raw` does not handing when it has no permissions to re-request the targeted message.
- When Koishi suggests the user to vote, they should send the user to vote page. (chaos3326)
- Balance quests:
    - Marisa flykiller amanita: 0.5 -> 8 kg; 0 -> 2 credibility, 1.25 -> 1.5x hearts.
- Balance items:
    - Strawberry -> decrease weight & value by around 25%.
- Balance adventures:
    - All foraging action now uses less flat energy.
    - Locations with mushrooms now may drop scissors as an epic loot.
- Add new quests:
    - Alice flykiller amanita
    - Chiruno frog
    - Sakuya fishing rod
- Add new locations & targets:
    - Misty lake - foraging: frog (common) & fishing rod (rare)

### 2025-08-26

- Fix `/accessibility character-preference remove` failed to respond (since last update).
- If `/minesweeper` component interaction fails to respond with interaction, try to edit the message normally.
- Silence `internal server error`-s received from discord when trying to respond to an action command (like `/hug`).
- Fix `/accessibility notification-settings change` failed to respond if used through the command (since last update).
- Fix `/accessibility notification-settings change`'s `notification` type parameter displaying the system name
    of notification options instead of their display name.
- Fix `/gift` not handing `nan` values. (superior_mac)
- Fix `/user discard-item` not handing `nan` values.
- Silence possible `message deleted` errors and `internal server error`-s received from discord in `/mod ban` and in
    the other moderation commands on timeout.
- Fix `item` (like in `/user discard-item`) parameter auto completion when the user has more than 1 different items
    and did not type in anything yet.
- Fix submitting items to a quest requiring weight (or value), increasing the target amount by submitted item count
    instead of their `property * submitted count`.
- Silence `unknown interaction` and `internal server error`-s received from auto-completing `/action` command's
    parameters.
- Silence `unknown interaction` and `internal server error`-s received from auto-completing a touhou character's name.
- Fix `/nsfwbooru` not showing any images. (kikhatadevin)
- `/nsfwbooru` is now uses `danbooru` instead of `gelbooru`. This required rather big changes internally.
    This also means that due to danbooru having gold upgrade disabled, limits the queries to 2 tags only.
- Fix guild rank up requiring (way) more credibility than intended beyond rank G.
- Fix `/mod` commands using the user's global name instead of their local.
- Add `automation-farewell` linking to `link-assets` cli command.
- Fix passing `%` in reason parameters failing the action.
- Fix `Bamboo forest - Foraging` collection actions were typed as `gardening` instead of `foraging`. 
- Fix `quest abandon` said in the response that the user accepted the quest instead of abandoned it. (.wakasagihime)
- Add `Goutokuji Mike` touhou character. (fariz_12134).
- Add `Yuiman Asama` touhou character.
- Add `Iwanaga Ariya` touhou character.
- Add `Watari Nina` touhou character.
- Balance items & quests for:
    - flykiller amanita: decrease item value & weight
    - onion: increase item value, follow with quest reward
    - carrot: increase item value, follow with quest reward, make quest require weight instead of amount for variance.
    - bluefrankish: increase quest rank to F.
- Add new adventure locations & targets:
    - Hakugyokurou mansion - gardening
    - Moriya Shrine - foraging
- Add rule based trie ip blacklisting to koishi web to protect it from AICDDOS attacks.
    Does not directly affect koishi bot, but helps performance wise a lot since they use shared resources.

### 2025-08-15

- `/gift` responses are now shown to everyone (excluding the error ones).
- Fix `/gift` allowed to gift decimals. (superior_mac)
- Fix message-copy did not move if message had only attachments (since last update).
- Fix message-copy did not handle forwarded messages as intended.
- Fix `choose` not having input length limit, making it fail on large inputs. (superior_mac)
- Fix `/gift` failing to gift if `inf` is given. Now it will gift all the hearts the user have. (superior_mac)
- Fix `/award` responding slowly.
- Fix `/take` responding slowly.
- Add daily bonus based on guild badge, it equals to half of the booster bonus.
    Booster bonus modified, so all of its values are dividable by 2.
- Fix expression parameters do not handle `sqrt(...)` with negative input as intended. (superior_mac)
- Fix expression parameters do not handle `floor(...)` with infinite input as intended.
    Also applicable for `ceil` and `round` as well. (superior_mac)
- Fix `/user discard-item` allowed discarded decimals.
- Fix `/user discard-item` did not handle discarding infinite amount of items.
- Fix `/user discard-item` responding slowly.
- Fix `/user unequip` responding slowly.
- `/accessibility preference-settings show` responses are now shown to everyone.
- Fix `/accessibility preference-settings show` responding slowly.
- `/accessibility notification-settings show` responses are now shown to everyone.
- Fix `/accessibility notification-settings show` responding slowly.
- `/accessibility notification-settings change` responses are now shown to everyone.
- Fix `/accessibility notification-settings change` responding slowly.
- `/accessibility preference-settings set-preferred-client` responses are now shown to everyone.
- Fix `/accessibility preference-settings set-preferred-client` responding slowly.
- `/accessibility preference-settings set-preferred-image-source` responses are now shown to everyone.
- Fix `/accessibility preference-settings set-preferred-image-source` responding slowly.
- Fix `/accessibility character-preference add` responding slowly.
- Fix `/accessibility character-preference remove` responding slowly.
- Add `/hello`.
- Fix some relationship prompts could fail due to losing interaction metadata somehow of the original interaction.
- Fix `/random` had no input value range.
- Add new extra stats: butchering, foraging, hunting, gardening, movement, health, energy.
- Add new `/adventure` command.
    This command allows you to go on an adventure to collect items.
    Note that while on adventure a few other features become disabled to be used.
    The starting available locations are: Human village outskirts, Human village vineyards, Ruins, Eientei mansion,
    Bamboo forest.
    Each location has their own target tasks you can select you want to do.
    After arriving at the place, the system will semi randomly chose an option to do.
    When you decide to go home, or when the system decides that you should go home, you head home.
    After you arrived home, the locked features become available again and you go on a resting period, not being able
    to go on an adventure while on it.
- Fix Flandre welcome style being broken due to emoji not being updated in code after being replaced (opecuted).

### 2025-07-07

- `snipe` now also looks into message snapshots' content (forwarded messages). (braindead_monke)
- Message copy now copies the snapshot instead of the message if the message has a snapshot (forwarded messages).
- `/action` is now also available when koishi is guild installed.
    Wanted to keep this as user install only, but since discord inserted ads into a related endpoint,
    made its show-up collide with the created blocking rule.
- `/murder` command was called `/kill` at multiple places. (superior_mac)
- `/user stats` on upgrade were not saving new entries correctly.
    (For like 2 months, if you are affected please drop a message.) (chaos3326)
- Fix `/ds` using wrong chapter title. (superior_mac)
- Fix `/mod mute` did not respond if the action failed due to missing permissions.
- Increase award (heart generation) for using commands to 50 (from 10).
- `/accessibility character-preference` responses are now shown to everyone (excluding the error ones).
- Add missing `Houjuu Chimi` touhou character.
- Add missing `Chirizuka Ubame` touhou character.
- Update `/roles collectible` command of support guild to correctly reflect better what each collectible role gives.
- Update `/mod` commands to not use vertical reason if given, to make it better readable. (tenshi_h1nanawi)
- Update `/oj` command to be up to date.
- Add missing `Michigami Nareko` touhou character.
- Fix `/accessibility character-preference add` responding slowly.

### 2025-06-17

- Fix `/guild quest-board` produced "invalid form body" when showing the quests of a guild that has no icon.
  (Actually just omitted section thumbnail as intended, but turns out you have to have thumbnail when using section.)
- `/ds` has been fully reworked. Now the user interface is shown using display components.
    This results in the tiles appearing larger.
- Fix `/coin-flip` responding slowly.
- Fix `/21` responding slowly.
- Fix `/lucky-spin` responding slowly.
- Fix `/daily` responding slowly. Now responds instantly after the initial calculations.
    Saving is done while the response is being sent. (alpha_514)

### 2025-05-26

- Increase `minesweeper` size from 5x5 to 5x6 (new largest allowed size).
- Add `/guild quest-board`.
- Add `/user quests`.
- Fix `shop upgrade` balance check had `required` and `available` balance reversed in its message (again).
    (aspecialguest)

### 2025-04-28

- Fix `anilist` commands did not respond if the media's constructed title was above embed title length limit.
- Fix `shop upgrade` balance check had `required` and `available` balance reversed in its message. (aspecialguest)
- `/shop` is now available globally.
- Add **5** images to `/meme`.
- Fix a `/pocky` (self) url being not well formed.

### 2025-04-06

- Fix `/to-do` did not use the user's local name & avatar. (Testers only)
- Stream notifications now use attachment streaming. (AH only)
- The user's equipped items' modifiers now affect their stats.
- `/ping-me-hime` command renamed to `/ping-me-alice`. (AH only)
- Retrieving external events (`top.gg` votes for now), do not stop when the db is being restarted. (aspecialguest)
- `/action` reply required more permissions than it actually needed possibly making a wrong client reply. (opecuted)
- `/hearts` moved to `/user hearts`.
- `/stats show` moved to `/user stats`.
- Add `/user equipment`.
- Add `/user equip`.
- Add `/user unequip`.
- Add `/user inventory`.
- Add `/user discard-item`.
- Update `/help`, readme and top.gg description.
- Add `6` items, although they cannot be acquired yet.

### 2025-03-19

- Reduce the required investment needed for changing an unset relationship by around 88%.
- `/coin-flip` now shows a large coin on large bets.
- Fix `/action` did not put the `client` as source if there were no targets. (Since last update.)
- Move `/stats upgrade` to `/shop upgrade-stat`.
- Stat upgrade now does not show the price in auto completion, instead prompts a confirmation messages.
- Allow upgrading stats of other users. Counts towards relationship deepening and boosting.
- Fix a bad condition failing guild automations clean up in the database when all clients are removed from a guild.
- Add global expression tracking, but no commands yet for retrieving it.

### 2025-03-09

- Fix `/action` and other action commands did reversed the invoking user preference (as they did it with the bot & user)
    when not targeting anyone.
- Fix `/love` was not using the users display name.
- Ridge love affinity percents of Koishi.
- How much value is added from an investment to a relationship is reduced to avoid inflating the value.
     Refund value increased on break-up to match the changes.
- Fix `/about`. `hata` is a framework for some time.
- Previously the divorce cost was increased due to changing the formula. The cost has been tuned back by around 25%
    on average.
- User balance getting now does multi-query instead of parallel-query. High parallelism failed the db connector and
    crashed `/daily` if the user had a lot of relationships uncached (20+).
- `/automation community-message-moderation` now zips the message's attachments that are within the upload limit.
- `/top-list` now uses the user's local name instead of their global.
- `/lucky-spin` is now available when user installed.
- Add new `/coin-flip` command. This command was planned for almost 2 years now, just never got to it.
- Add Nue bot.
- Fix the components prompting relationship divorce decrement were not working (since last update).
- Minimum Relationship deepening increased from 1 to 2. Now gives half the amount for indirect relationships.
- Purchasing for yourself (includes daily, but excludes stat upgrade for now) now increases your relationship value
    by 1% (min 2). If purchasing for somme-one who is non-related then the amount is halved.
- Purchasing for related (includes daily) now boosts the relationship. Giving you 5% of the amount (min 8) as balance.
    Gives half of the amount to them. All amounts are halved if the relationship is indirect. Has 22 hour cooldown.
    Both sides of the relationship has their own cooldown, so technically could be used from both sides.

### 2025-02-25

- `/autommation welcome` now will not welcome users in guilds where they were welcomed recently.
- `/autommation farewell` now will not farewell users in guilds where they were farewelled recently.
- Fix love affinity percentage had bottom heavy distribution instead of scattered. (Since first relationship update.)
- Fill out the relationship extend rules.
- `/shop roles`, `/shop divorce-papers`, `/shop buy-relationship-slot` now only allows you to gift to anyone who is
    related, or you must have the required roles to gift to anyone. This is to match the new `/gift` behaviour.
- Fix `/shop burn-divorce-papers`, `/shop buy-relationship-slot` not saving the "deepened" relationship which could
    lead the deepening to be lost.
- Relationship request & relation auto completion now works with duplicate (or highly familiar) user names.
- `/gift` now has `related` and `someone-else` parameters from previously only `target`.
- `/gift` now allows you to gift to anyone who is related to you even if you do not have any of the required roles.
- Fix `/shop roles` did not "deepen" the relationship between the users.
- Now you will not be promoted to gift someone something if you cannot gift them.

### 2025-02-16

- Add spam protection for `top-gg` voting to fix a top.gg webhook + nginx bug.
    (Seems like many people did not like to get 4 rewards at once.)
- The default notification delivering client for `top-gg` votes should be `Koishi`. (ongmylinh9)
- `/shop sell-daily` removed.
- Add more safety code to make sure users don't go negative. Especially for getting `/gift` to send negative amount.
    (.theclosedeyesoflove.)
- `/automation reaction-copy`, `/move-channel`, `/move-message`, `/move-messages` commands now uses streaming for 
  attachments.
- `/accessibility` now available when user installed.
- `/rules` updated (support guild only). Now it includes a "bot access select" that will assign a role to you to give
    access to the selected bot & prefer it.
- `/shop roles` now has a `related` and `someone-else` parameters allowing you to purchase them for other people as
    well. If the user is related it also "deepens" your relationship as well.
- Buying a relation shop for someone else using `/shop buy-relation-slot` or by any other means now delivers a
    notification.
- Burning divorce papers of someone else using `/shop burn-divorce-papers` or by any other means now delivers a
    notification.
- Add 6 new relationship extend rules.
- `/relationship divorce` has been rebranded to `relationship break-up` for better clarity.
    `divorce` at other places is not changed yet. (aspecialguest)

### 2025-02-08

- `/user avatar` & `/user banner` used the user's full name instead of the local display one.
- `/to-do` now removes the components from under the message on deletion confirmation if the entry was deleted already.
- Fix voting on koishi was not working since last update. (Messed up bot check in the web-server.) (fariz_12134)
- In `/21` it turned out the bot player is too weak, so now has 25% to play with increased difficulty.
- `/automation welcome style` now affects which client welcomes if there are multiple options. (opecuted)
- `/automation farewell style` now affects which client farewells if there are multiple options.
- Add new relationship sharing rules to share sisters. From previously 13 / 49 rules, now 21 / 49 are implemented.
    More sharing rules are planned in the future. Note that it may look like as less than half is done currently,
    but at the end many will be just marked as `N / A`.
- Now `/proposal create`'s notification prompts the user to either accept or reject the relationship request.
- Now `/relationship divorce` prompts the user to burn their divorce papers.
- Fix `/shop buy-relationship-slot` when buying for someone related could set investment as `float` causing
    `/relationship divorce` to fail.
- `/shop burn-divorce-papers` now has a `related` and `someone-else` parameters allowing you to burn divorce papers
    for your beloved. If the user is related it also "deepens" your relationship as well.
- The following feature is added, but not working due to Discord not telling the bot who are in the channel:
   If `/proposal create`, `/proposal cancel`, `/proposal reject` or `/proposal accept` is used in a private channel
   of the source & target users, then the notification is delivered into that channel regardless of notification
   settings. With the accept & reject components also added onto `/proposal create`'s notification this should make
   creating relationships in private channels shrimple.
- When using `/proposal create` against a bot, now it delivers the accept notification into the same channel.
- Decrease global relationship value increase on divorce to limit abuse.
- Change how much burning a divorce paper costs. Fix amount added & random amount is lower.

### 2025-01-28

- Fix `/21 mode:single` allocated the user's balance before checking the bot's. (getj1nxed1)
- Fix `/gift` gifting the hearts back to the gifter. (from last december update). (fariz_12134)
- Fix `/plugin` commands did not forward exception traces to the response. (For like 9 months, owner only)
- Fix `/relationship info` did not check relationship targeting correctly at the case of extended relationships.
    (fariz_12134)
- Fix `/relationship info` included your `waifu`'s `unset` relationships while they should not.
- Fix `target already has mistress` & `target already has mama` checks were reversed in `/proposal create`.
     The selection logic was wrong and somehow escaped.
- Add new relationship sharing rules to share your related's waifus.
    This is basically the reverse of the sharing rule added previously.
    With this all from waifu and to waifu sharing rules are done. More sharing rules are planned in the future.
- `/proposal create` and `/proposal accept` now prompts you to buy a new relationship if you have sufficient.
- Fix `/automation welcome` style: flandre not working since like jan 25. (remiscarletworld)
    (Updated the emoji, but forgot its used in the code ofc)
- `/shop buy-relationship-slot` now has a `related` and `someone-else` parameters allowing you to buy relationships
    for your beloved. If the user is related it also "deepens" your relationship as well.
- `/proposal create` now prompts to you to buy a new relationship when proposing to a bot with `n / n` relationships.

### 2025-01-12

- Fix `/gift` did not handle the case when `allocated > balance`.
- Fix `/gift` did not handle the case when `balance < 0`.
- Fix `/mod regret-un-ban` failed on checking whether the user can be regret-un-banned (again).
- Fix `/daily` did not show top.gg reminder as intended.
- Fix `/show burn-discovery-papers` could not be confirmed (since previous update).
- Rename `/shop buy-waifu-slot` to `/shop buy-relationship-slot`.
- Rename `/propose` to `/proposal create`.
- Add new `kind` parameter to `/proposal create` to define what type of relationship you want to create.
- Relationships now can be the following type: `waifu - waifu`, `big sister - lil-sister`, `master - maid`,
   `mama - daughter`. When using `/proposal create` or `/relationships update-unset` you can only select the left side.
- A single user can be "claimed" multiple times (depends on the relationship's type). A user can have only one
    waifu, mama and master, but many daughters, maids and sisters.
- "Claiming" a user now uses up a relationship slot from them as well.
- Add support for extended relationships. Most relationships are shared through a waifu. Except master.
- Rename `/waifu-info` to `/relationships info`.
- `/relationships info` now also shows relationships by type & the "extended" relationships too.
- Rename `/divorce` to `/relationships divorce`.
- `/relationships divorce` now does not require the target user to pay back half of the hearts.
- `/relationships divorce` now pays back and decreases the relationship value of the user based on how much they put
    into the relationship. More put in = bigger payback & less decrease.
- Bots do not auto divorce on receiving a new proposal.
    This is not fully implemented yet, but they will divorce users based on when they were last interacted with.
- `/daily`'s `related` parameter now allows picking users from the "extended" relationships.
    When picking a user who is related through someone else, the relationship value with the middle person is increased.
- Relationship value calculation changed (its lower in general).
- Now each relationship stores how much its users contributed to it.
     The user who proposed the relationship will start with `1000` as "put in value" while the other one
     with `0`.
- Add `/relationships update-unset` command to update the the type of the old relationships.
    There is a criteria that only the user who put enough "love" into the relationship can update them.
    It is usually the "source" user. At the case of old "bi-directional" relationships both user can update them.
- User affinity calculation changed. This affects `/love`, `/proposal create` and `/relationships info` commands.
- `/propose` and `/relationships` commands are now available when user installed.
- All existing proposals have been refunded.

### 2024-12-14

- How balance is handled is completely rewritten; hoping not much new bugs were made.
- `/gift` is now affected by `accessibility` & picks up nick names.
- `/award` is now affected by `accessibility` & picks up nick names.
- Add new `/accessibility notification-settings change notification_type: gift` option.
- `/daily` now respects the user's nick name.
- When playing `/21` in single player player mode now you are playing actually against the bot.
    The bot is required to have enough hearts & its balance also changes depending on the outcome.
- `/daily` does not mix `love` and `hearts`  words, now it uses only `hearts` to have it consistent.
    Perhaps related to a future update?
- Users without a balance entry in the database can also retrieve hearts randomly just by using commands.
- `/daily` is now available when user installed.
- Rename `/heart-shop` to `/shop`.

### 2024-12-04

- Fix commands using `booru` were not working (since last update).
- Fix a few new edge cases popping up in `auotmation touhou-feed` due to recent changes.
- Add new `/accessibility notification-settings change notification_type: vote` option.
- Voting on Koishi on `top.gg` now triggers a notification.
- `top.gg` vote rewards now scale with roles.
- `/daily` now gives higher reward if a user is a booster.
- Update `/daily` message to include how much streak the user lost.
- Rewards are now dynamic.
- `/hearts` rewritten to support dynamic reward rendering.
- Add `extrenal_events` plugin.

### 2024-11-21

- Fix `/oj card` `Red & Blue` had its asset incorrectly assigned.
- Fix `/oj character` `Mimyuu (Jailbird)` had its hyper incorrectly linked.
- Fix `/oj character` `Mimyuu` did not have both of its hypers linked.
- Fix `gateway timeout` were propagated while acknowledging in `/daily`.
- Fix `internal server error` were propagated in `/automation log satori` presence logging.
- Fix `/mod mute` now handles when the user leaves while the action is performed.
- Fix `auotmation touhou-feed` not updating when: a role is deleted, a role is modified, a role is given / taken.
- Add `self-target` rendering to `upload-action-assets` cli command.
- Update `Krila` -> `Krilalaris` in `/OJ card` `Bloodlust` & `/OJ character` `Krilalaris`.
- Add new `Claim poll role` button into `/rules` (support guild only).
- Add `Alice` bot.
- `/lap-sleep` command now uses `lap_sleep` tag in its images' names (from `lap-sleep`).
- Add **1** images to `/kon`.
- Add **9** images to `/hug`.
- Add **2** images to `/kiss`.
- Add **2** images to `/lap-sleep`.

### 2024-10-27

- Fix `/automation log-satori` activity timestamp difference rendered incorrectly.
- Fix `/automation log-satori` emoji difference rendered incorrectly.
- Fix `/automation log-satori` not separating added activities enough from entries under them.
- `/automation log-satori` now correctly shows custom & hanging activities.
- Fix `/snipe` did not update `embed.footer` correctly when switching between detailed entity views.
- Fix `automation touhou-feed list-channels` failed if the channel had too much (around 40+) characters tagged.
- `/vocaloid` is now available when user installed.
- Add more touhou character nicks for better matching.
- Add **6** images to `/hug`.
- Add **22** images to `/stare`.
- Fix `/automation farewell` was not working since localization support was added.

### 2024-10-13

- Add `Vivit` touhou character.
- Add `Prismriver Layla` touhou character.
- Add `Mishaguji` touhou character.
- Add `Okazaki Yumemi` touhou character.
- Add `Miyadeguchi Mizuchi` touhou character.
- Add `Genjii` touhou character.
- Add `Hourai` touhou character.
- Add `Shanghai` touhou character.
- Add `Yumeko` touhou character.
- Add `Konpaku Youki` touhou character.
- Add `Tokiko` touhou character.
- Add `Label` touhou character.
- Add `Jacket` touhou character.
- Add `Goliath` touhou character.
- Add `Haruru` touhou character.
- Add `Tsubame` touhou character.
- Add `Akiyo` touhou character.
- Add `Satowa` touhou character.
- Add `Yorumi` touhou character.
- Add `Tomomi` touhou character.
- Add `Unnamed Exotic Girl - 20000-hit Girl` touhou character (really could not find how it is called).
- Add `Unnamed Exotic Girl - Cleaning Maid` touhou character (really could not find how it is called).
- Remove `embed.author` in `/ds`. The existence of `message.interaction` field makes it duplicate.
- Add `convert_action_asset_formats` cli command to help with registering new images.
- Add `upload-action-assets` cli command to help with uploading new images.
- Add many touhou character nicks for better matching.
- `/pocky (self)` images now have their own `pocky_self` tag.
- `/like` images now use a shared `like` tag in their names.
- Add **14** images to `/meme`.
- Add **20** images to `/hug`.
- Add **10** images to `/kiss`.
- Add **5** images to `/pat`.
- Add **2** images to `/fluff`.
- Add **377** images to `/stare` (74 is so nue).
- Add **1** images to `/pocky-kiss`.
- Add **2** images to `/lick`.
- `/sex` now silences when discord is derping. Also tries to respond with a normal message if Discord is slow.
- `/sex` now has rate limit per `user_id` as well (teehee).
- Fix `/sex` rate limit was not updated on repeated uses.

### 2024-09-26

- `/todo list` now allows filtering.
- `/todo list` now allows switching between pages.
- Fix `/safebooru` returning incorrect content type headers when auto completing. (So just a workaround.)
- Fix `Game21JoinRunner` not updating the message on timeout.
- `/ask` is now a global command & available when user installed.
- `/oj` command's dataset updated.
- `/oj` is available when user installed.
- `style-text` and `/style-text` commands are available when user installed.
- `escape` now available when user installed.
- Add `/peg` command.

### 2024-09-15

- Fix `Teireida Mai`'s nick shadowing `Mai` in `/touhou-character`.
- Fix `Game21PlayerRunner` tried to add interaction waiter after failed to create the message.
- Fix `/lucky-spin` infinite heart glitch, teehee.
- Fix `format-time` applying `timezone-offset` the wrong way around.
- Fix `/21` multi player timeout not editing the message.
- Rebrand `CursedSakuya` to `ToyKoishi`.
- `/format-time absolute` now has new `time-zone` and `daylight-saving-time` parameters.
- Fix `ZeroDivisionError` in event payload analyzer. (This is a new discord feature testing tool actually.)
- Fix `/heart-shop roles` used the user's global avatar instead of the local one.
- Fix action commands (such as `/hug`) used black color if a user had no color (instead of no color).
- Add `/mod edit-ban-reason` command.
- `/daily` now shows the waifus on cooldown too. Also shows their cooldown too.
- Fix `/daily` telling someone is not a waifu if they are on cooldown.
- Ignore a random permission error caused when responding to an action command like `/hug`.
    When this happen the client will try to default back to sending a normal message.
    Tho that would fail on permission check probably.
- `anilist` commands are now available when user installed.
    This includes: `/show-anime`, `/find-anime`, `/show-character`, `/find-character`, `/show-manga`, `/find-manga`.
- Fix `/trivia` removed embed author on chained interactions when completed. (Caused by a Discord change)
- Fix `escape` now escaping grave character. (Forgot to add it back after fixing `escape` previously.)
- `/minesweeper` now uses `:skull:` emoji when used through orin.
- Fix `/ds` underflow in yukari skill calculation. 
- Fix `/emoji` commands not showing up (support guild only).
- Fix koishi news are not auto crossposted.
- `/plugins list-all` and `/plugins list-per-client` merged into one `/plugins list` command. (Owner only)
- `/plugins list` is now paged. 
- Add new `/stare` command with **70** image.
- Add **3** image to `/pat`.
- Add **13** image to `/hug`.
- Add **5** image to `/fluff`.
- Add **1** image to `/kon`.

### 2024-08-20

- `/gift` is now available when user installed.
- `/touhou_calendar` is now available when user installed.
- `/touhou_character` is now available when user installed.
- All action commands (like `/handhold`) are available when user installed.
- Fix an error in `/21` multiplayer timeout not updating the embed.
- `image_refresh` now handles the case when the message is deleted.
    Apparently this edge case is pretty common scenario.
- `/kanako` now handles the case if the message is deleted on timeout.
    Apparently this edge case is pretty common scenario.
- `/minesweeper` now aborts the command if the client is affected by slowmode in the channel.
    Apparently this edge case is pretty common scenario. It is an api bug too.
- Add `/user banner` command.
- Add `Gengetsu` touhou character.
- Add `Mugetsu` touhou character.
- Add `Mai` touhou character.
- Add `Yuki` touhou character.
- Add `Sariel` touhou character.
- Add `Kurumi` touhou character.
- Add `Meira` touhou character.
- Add `Louise` touhou character.
- Add `Elis` touhou character.
- Add `Rika` touhou character.
- Add `Sara` touhou character.
- Add `Kikuri` touhou character.
- Add `Shingyoku` touhou character.
- Add `Orange` touhou character.
- Add `Yuugen Magan` touhou character.
- Add `Ruukoto` touhou character.
- Add `Noroiko` touhou character.
- Add `Rengeteki` touhou character.
- Add `Matenshi` touhou character.
- Add `Wayousei` touhou character.
- Add `Ayana` touhou character.
- Add `Kokuu Haruto` touhou character.
- Add **5** image to `/kon`.
- Add **5** image to `/kiss`.
- Add **1** image to `/pat`.
- Add **3** image to `/hug`.
- Add **1** image to `/lick`.

### 2024-08-07

- `/calc` is now available when user installed.
- Allow expressions in `/gift` command for `amount` parameter.
- `/format-time` is now available when user installed.
- `/hearts` is now available when user installed.
- `/21` is now available when user installed. Also available in private channels too.
- `/21` multiplayer now uses invoking user only messages instead of private messages.
- `/21` multiplayer now also refunds if everyone loses.
- Fix unsupported operand in `/lucky-spin`. (since 2024-07-23)

### 2024-07-23

- Fix `/heart-shop roles` rejected if you had the same amount as required.
- Fix `/lucky-spin` float precision issues causing heart loss.
- Fix `/9ball` displayed who invoked the command in both `embed.author` and in the command headers as well.
- Fix `bozosort` now should handle listings with `as` keywords correctly.
- Fix `&execute` removed empty lines from input causing unexpected behaviours when working with multi-line strings.
- Fix `embed_image_refresh` now does not force update external images that the client(s) cant see.
- Add new error messages when an interaction raises.

### 2024-07-14

- Fix anilist query returned on rate limit instead of retrying.
- Fix various errors when handing date times. Couldn't compare date time with timezone without. (Since last update)
- Add new `/automation farewell` commands. Sends farewell messages when a user is removed from a guild.
    Add initial styles for: flandre, koishi, orin and yoshika.
- `/automation welcome` messages now also mention who created the image.
- Fix discord misbehaving at a few cases when `/action` responding.
- Add **3** image to `/pat`.
- Add **12** image to `/kiss`.
- Add **26** image to `/hug`.
- Add **2** image to `/pocky-kiss`.
- Add **1** image to `/feed`.
- Add **2** image to `/lap-sleep`.
- Add **1** image to `/pocky-kiss` (self).
- Add **7** image to `/like`.
- Add **1** image to `/fluff`.

### 2024-07-07

- Add `nazrin` easter egg to `/mod mute`.
- Add **6** image to `/pat`.
- Add **10** image to `/kiss`.
- Add **16** image to `/hug`.
- Add **3** image to `/pocky-kiss`.
- Add **7** image to `/feed`.
- Add **1** image to `/lap-sleep`.

### 2024-06-12

- `/ds` does not require `manage messages` permission anymore, only `use external emojis`.
- Fix `/ds` did not reset `skill` on restart.
- Fix `/ds` had `next` button inactive when finishing the last stage of a chapter.
- `/automation reaction-copy list-channels` did not sort channels without categories.
- `/automation reaction-copy list-channels` showed different output for each client.
- `/automation reaction-copy list-channels` now also shows in which channels the client(s) cannot copy the message.
- Add `/automation reaction-copy parse` command.

### 2024-05-31

- Fix `user_settings` table primary key stopped working (???). Could restore 3 / 5 affected entries.
- Add `Tsukumo Benben` touhou character.
- Add `Tsukumo Yatsuhashi` touhou character.
- Add `Kotohime` touhou character.
- Add `Asakura Rikako` touhou character.
- Add `Anaberal Kana` touhou character.
- Add `Ellen` touhou character.
- Add `Sokrates` touhou character.
- Add **34** image to `/kiss`.
- Add **38** image to `/hug`.
- Add **1** image to `/lick`.
- Add **5** image to `/lap-sleep`.
- Add **1** image to `/fluff`.
- Add **7** image to `/pat`.
- Add **1** image to `/pocky-kiss`.
- Each automation under `/automation` now has separate `enabled` and `channel` fields.
     This also changes the command structure.

### 2024-05-21

- Fix `/action` suggestion cases where `source == target` (Now they can suggest the same character as expected).
- Action commands such as `/hug` now have reduced chance to select a character for the other user(s) that you
    preferred yourself.
- `cosplay` is now a new action tag, so `tsukasa` + `ran` kons are now separated to `kon` + `tsukasa`
    and `cosplay` + `tsukasa` + `ran`. In short tsukasa cosplaying as ran wont count as ran anymore!!
- Add **4** image to `/kiss`.
- Add **6** image to `/hug`.
- Add **2** image to `/feed`.
- Add **1** image to `/lick`.
- `/automation welcome` now instead of removing the components disables them.

### 2024-05-14

- Add new `/lap-sleep` interaction with **18** image.
- Add **1** image to `/lick`.
- Add **3** image to `/hug`.
- Add **2** image to `/like`.
- Add **5** image to `/kiss`.
- Make the text on `orin-body-collecting` more readable.
- Fix Cursed Sakuya's headers.
- Orin joins the club.
- Add new hidden `/action` command. You have to user install a bot to use it.
- Fix a bug in action commands such as `/hug` that reverse sorted images by match rate producing wrong results
    if many images were matched partially.

### 2024-05-10

- Moving message now wont fail on empty messages (they are ignored).
- Moving message now also moves polls.
- Action commands such as `/hug` now also attaches who created the image if known. 
- Add new `generate-action-assets` cli command.
- Action commands preference system is redone to provide better output. Preferred count is also lowered to 6 (from 10).

### 2024-04-28

- Add new `link-assets` cli command.
- Add **6** image to `/like`.
- Add **9** image to `/kiss`. Also remove 1 for being too explicit.
- Add **1** image to `/pocky-kiss`.
- Add `Shinki` touhou character.
- Add **4** image to `/hug`.
- Add **1** image to `/pat`.
- Add **1** image to `/feed`.
- Add **2** image to `/kon`.
- Add **1** image to `/lick`.
- `/automation welcome reply` now will prompt an error message if the user already left.
- Fix an error in `/automation logging satori` when rendering activity type change.
- Move `/accessibility notification-settings set-notifier` to `/accessibility preference-settings set-preferred-client`.
- Add `/accessibility preference-settings show`.
- Add `/accessibility preference-settings set-preferred-image-source`.
- Action commands such as `/hug` now respect `preferred-client` when replying.
- Action commands now respect `preferred-image-source`.
- `/automation log-satori` now also logs `reaction-add` and `reaction-delete` events.

### 2024-03-31

- Add `Hakurei Miko` touhou character.
- Add `Install me!` button under `/about`.
- Fix a `snipe` bug when sniping reactions.
- Add **4** image to `/pocky-kiss` (1 was there just unused).
- Add **33** image to `/pat`.
- Add **1** image to `/like`.
- Add **26** image to `/lick`.
- Add **1** image to `/kon`.
- Add **36** image to `/kiss` (1 was there just unused).
- Add **51** image to `/hug`.
- Add **2** image to `/fluff`.
- Sort `/pocky-kiss` images alphabetically.
- Grouped image handlers how will go though every registered handler before failing.
- Sending some embeds failed.
- Koishi, Flandre, Yoshika, Cursed Sakuya now can be user installed.
- Fix Internal server error when requesting a non existing guide page.

### 2024-03-18

- Add `feed` interaction with **13** image. (Will get more in the future obviously.)
- Fix interactions like `/kiss` counted the invoking user into the cooldown since a previous update fixing source
    user's mention showing up incorrectly.

### 2024-03-02

- Add **1** image to `/like` interaction.
- Add **1** image to `/kon` interaction.
- Refreshing embed images is now retried **2** times. Turned out once is not enough.
- `/automation log-user`, `/automation log-emoji`, `/automation log-sticker`, `/atiomation log-satori` now requires
    `embed links` permission as intended.
- `/automation log-mention` now requires `attach files` permission as intended.
- Add new `daily reminder` options to `/accessibility notification-settings change` command (false by default).
- Add new `/accessibility notification-settings set-notifier` command allowing you to configure who should deliver
    your configurations.
- Add new `daily_reminder` plugin. Linked to the newly added notification setting.
    Notifies the user about not claiming their daily just because they would lose their first streak.

### 2024-02-18

- Add **2** blacklisted (explicit) tags to safe booru queries.
- Add **1** image to `/meme` command.
- Add **2** image to `/kon` interaction.
- Add new `/fluff` interaction with **68** image.
- Add `pocky` alternative version of `pocky-kiss` reply interaction.
- Add **1** image to `/pocky-kiss` interaction.

### 2024-02-03

- Add `list of shame` to booru image handler to filter out artists who use ai.
- `/automation touhou-feed` now respects `embed links` permission.
- Action command replies, such as `/hug` replies now mention the invoking user as intended.
    Was intended to be part of the last update, but turned out replies work a little differently this regard.
- Add **6** image to `/kon` interaction.
- Add **6** image to `/meme` command.
- Add new `/automation community-message-moderation log-state` and `... log-channel` commands.
- Fix `/mod regret-un-ban` failing. (Since last update.)
- Add **1** image to `/like` interaction.

### 2024-01-17

- Add new `automation_community_message_moderation` plugin to allow users vote for deleting messages.
- Add new `/automation community-message-moderation` commands to configure the feature..
- `/automation welcome` replies now mention the invoking user as well to fix `source-user` was not showing up correctly
    in the message's content. (Discord issue)
- Action command and replies, such as `/hug` now mention the invoking user as well to fix `source-user` was not
    showing up correctly in the message's content. (Discord issue)

### 2023-11-13

- When claiming roles (in rules) the original message was edited instead of new being created.
    The fact that it worked before makes it sus.

### 2023-12-31

- Separate image commands into multiple directories.
- Add blacklist for waifu api images to filter a little bit too spicy images out.
- Write new `/meme` command now filled with berigoos!!
- Add headers for Cursed Sakuya.
- Add assets & their information to `pocky-kiss (self)` interaction.
- A few `pocky-kiss (self)` images were registered incorrectly (duplicate, bad character or being omitted).
- Add **2** image to `/kon` interaction.
- Separate the `image_handling_commands` into multiple plugins.

### 2023-12-17

- Add **8** image to `/kon` interaction.
- Action commands (such as `/hug`) now user the color of the user.
- Action replies now use the color of the user.
- `/automation reaction-copy` always only selected the first client. (Messed up the fix last update.)
- Add `flandre` themed welcome style. Flandre will use her own style by default.
- Add `/automation welcome style` command where you can select a non-default welcome style as well.
- Rename `/automation welcome button` to `/automation welcome reply-buttons`.
- Add `Your greeting` welcome reply button.
- `/automation welcome reply-buttons` now sends reply with the color of the user.
- `/heartshop roles` costs and names adjusted.

### 2023-12-09

- `/waifu-info` no longer sets `embed.timestamp` since it shows the same date as when the message was created at.
- `/automation reaction-copy` did not select the first client satisfying the required permission.
- `/automation touhou-feed` now handles permission changes without cancelling itself.
- Add `embed_image_refresh` plugin which allows refreshing embed image if requested.
- `/atiomation welcome` now refreshes embed image.
- `/automation welcome button` now refreshes embed image.
- Action commands (such as `/hug`) now refresh embed image.
- Action replies now refresh embed mage.
- Add **1** image to `/kon` interaction.
- Add new sex tier (`totally sex`).
- Add headers for all feature clients.
- Fix `AttributeError` in `/automation log satori`'s `guild_delete` event handler (from feature-clients update).

### 2023-11-19

- Add `Satsuki Rin` touhou character.
- Touhou feed now has a 80% chance to skip images if there are too many characters on it.
- `/automation welcome button` now has its own emoji for each button label.
- `/automation logging` messages are now more colorful.
- Actions such as `/hug` now support targeting roles.

### 2023-11-05

- Add `/automation welcome button` command.
- `automation_welcome` now can put a button under the welcome message to reply.
- Fix a `/automation` bug that made new guilds to not be correctly stored in the database.
- Add `automation_chat_interaction` plugin which will randomly trigger after a message is sent.
    It has different context presets that will send a topic related message.

### 2023-10-31

- Add `/blacklist` commands. These are owner only.
- Reaction copy, action reply and all interaction commands now respect the blacklist.
- Speed up koishi startup by 3 seconds.

### 2023-10-15

- Add **3** image to `/kon` interaction.

### 2023-10-08

- Fix `/snipe` errored when adding a sticker. This was a quickfix pushed after last update.
- `/sex` now has a new 7th tier with 0.2% chance.
- `/automation welcome` messages will use colored embeds, following the scheme of `/hug` and such.
- `/automation welcome` now will send the same message if a user rejoins the guild.
- Fix `/mod mute` now aborts if the target user is an admin. You cannot mute admins.
- Fix `self-mod mute` now aborts if the invoking user is an admin. You cannot mute admins.
- When clicking on `accept rules` / `claim announcements role` it will acknowledge the interaction to avoid timeout.
- Actions like `/hug` sometimes timed out thanks to Discord lagging. If that happens now a normal message will be sent.
    Since these are popular commands it happened once every few week.
- Fix `/automation reaction-copy` did not ignore reactions of bots.
- Replying to an action such as `/hug`, will work even if the message starts with a slash.
- Add **1** image to `/like` interaction.
- Add **2** image to `/kon` interaction.
- `/about field: cache` now also includes the about components.
- `/help` responses now include a close button.

### 2023-09-30

- Add `1` image to `/kon`.
- `/pocky-kiss` images have been uploaded and their creator referenced. (Self pockies excluded for now.)
- Fix the touhou character preference deleting. Before it yeeted all entries. :KoishiFail:
- Notification settings are now separated down from user common model and accessibility.
    They got their own model, plugin and tests as well.

### 2023-09-17

- Add missing `Yamashiro Takane` touhou character.
- Add missing `Komakusa Sannyo` touhou character.
- `/automation welcome` now sends images.
- Now you can reply with interactions (such as `hug`, ...) on welcome messages.
- Restructure old `/accessibility` command, now `notification-settings` is a sub-command group (also rename commands).
- Add new `/accessibility character-preference` commands (show, add and remove).
- Actions, such as `/pocky-kiss` now will respect your character preference.

### 2023-09-09

- Add **1** image to `/like` interaction.
- Add new `/kon` interaction (with **41** image!!).
- Fix `/automation log-satori` sent `guild_user_update` events to all guilds instead of just the current.

### 2023-09-03

- `/ds play` discord lag checking had bad condition. :KoishiFail:
- `/mod top-list` now disables the `next` button if there is nothing next.
- `/mod top-list` is now partially tested. (So less bugs, yay).
- `/top-list` and `/mod top-list` outputs are now standardised.
- `/automation log-sticker` now uses `2` embeds, so Discord will stop adjusting embed width to sticker size!!!
- `/snipe` now uses `2` embeds for stickers, for the same reason as above ^.
- `/automation log-users` now says how much users are in the guild!!
- `/automation log-satori` now sends messages for guild profile updates.

### 2023-08-23

- Fix `/snipe` assigned bad `yeet` button for emojis, causing it to not pop up the confirmation form.
- `Renes` now will tell where `Alice` went live.
- `/top-list` now has buttons to move between pages!.
- `/top-list` is now tested.
- `/top-list` color scheme updated.
- Fix error while creating new `/automation` entries.

### 2023-08-16

- Fix `/automation log-satori` raising on activity create. :KoishiFail:
- Fix `/automation log-satori` initial message raising on activity (without custom). :KoishiFail:
- Add `Yomotsu Hisami` touhou character.
- Add `Mitsugashira Enoko` touhou character.
- Add `Tenkajin Chiyari` touhou character.
- Add `Son Biten` touhou character.
- Add `Nippaku Zanmu` touhou character.
- Add `6` new images to `like` interaction.
- Add `/like` as an actual command.
- Fix `/automation reaction-copy` raising when turned off.

### 2023-08-11

- `snipe` now checks for the new `create-guild-expression` permission when borrowing.
- `/automation reaction-copy list-channels` now has new `refresh` and `close` buttons.
- `/automation log-satori` initial message now shows user presence.
- `/automation log-satori` now creates initial messages for every channel and not only for auto-started ones.
- Fix `/ascii avatar` command now wont ignore `size` parameter when getting global avatar.
- `/ascii` commands now support a new `colored` parameter.

### 2023-07-25

- `/automation welcome` now respects onboarding.
- Add `/automation reaction-copy role-set` allowing to specify an additional role for the feature to be used by.
- Add `/automation reaction-copy role-remove` to remove the role.
- Rename `/automation show-all` to `/automation list-all`.

### 2023-07-24

- Add `2` new images to `like` interaction.
- `/automation log-user` messages show `user flags` and `display name` fields.
- `/automation log-satori auto-start` messages show `user flag` and `display name` fields.

### 2023-07-22

- `/user info` now shows 3 new fields: `user flags`, `guild profile flags`, `display name`.

### 2023-07-15

- `touhou-feed` now works in media channels too.
- Rewrite `anilist` plugin and fix various bugs.
- Koishi now uses a more package-like format to keep it matched with best hata practices.

### 2023-07-03

- `/automation` settings are not lost anymore on restart. It got its own db table and load / save logic.
- `/automation` command is now public. This includes `welcome`, `log-emoji`, `log-sticker`, `log-mention`, `log-user`.
    `log-satori` is not public and probably will not be in the future either.
- `touhou-feed` is now an option of `/automation`. Guilds that used it before have it set as `true` by default.
- `reaction-copy` is now public.
- `reaction-copy` is now an option of `/automation`. Guilds that used it before have it set as `true` by default.
- Fix `reaction-copy` case: users could target channels they had no access to. 

### 2023-07-01

- Add `2` new images to `like` interaction.
- `Satori` now will auto crosspost messages in the new `koishi-news` channel.

### 2023-06-17

- When replying on an interaction (such as: `hug`, `kiss`, ...) now supports an additional `like` action.

### 2023-06-11

- Fix `/meme` got `forbidden` back from reddit.

### 2023-06-05

- `booru` tags are now separated by `,` (from `|`).
- Fix `booru` command autocompletion ignored already defined tags.
- Parsing multiple `booru` tags improved. Now they handle more amount and more different characters too.

### 2023-05-30

- Fix `satori log` channel check. When channel's name was not decimal the conversion was handled incorrectly.
- Fix `/snipe` when switching between choices. (From previous update.)
- Add `/snipe soundboard-sound`.

### 2023-05-29

- Add 3 new items to `/trivia`.
- Add `/snipe message`.
- `snipe / detials` and `snipe / actions` will not drop exception if the entity is yeeted.
- `/automation log user` now colors embeds + add new `Guild profile flags` field.
- Fix `/help` command's header formatting.

### 2023-05-08

- Rewrite `/trivia`. Now it is fully Koishi themed.
- Fix broken channel name changer (support guild only feature).
- Booru image handler now handles connection reset. Added retry too.
- Booru image handler now handles better if the response structure is invalid.
- `/ds` now handles discord server errors better. It will try to edit the message instead of destructing the game.

### 2023-04-25

- Fix `touhou-feed` now handles gateway-timeout and other server side errors.
- Fix `/touhou-calendar` now handles the case correctly when there are 0 users in a month.
  In case someone wanna copy and modify it.
- Fix `Renes` (bot) now reads `Est`'s name instead of using a hardcoded one.
- Fix `/role-info` now shows integration name as intended.
- `/mod` commands now have `notify-user` parameter as `false` by default.

### 2023-04-14

- Remove redundant embed fields (example: embed footer that tells who called the command).
- Add `close` button to `/about`.

### 2023-04-11

- Fix `/mod top-list` rendered `sorted by` embed field incorrectly.
- Fix `/mod top-list` counted `self-mod` calls.

### 2023-04-07

- Fix `/mod ban`'s Orin easter egg ignored the actions done directly by the user.
- Add `/mod top-list` command.
- Add a new interaction where `action` command responses (for example of `hug`, `kiss`) can be replied with an
  `action`'s name to produce an inline action reply.

### 2023-03-26

- Fix the bug causing dungeon sweeper stages to be yeeted when a record is beaten has been (finally)
  identified and fixed.

### 2023-03-24

- Fix a bug in a dependency caused tasks to be garbage collected prematurely.
  This left a few commands like `/safebooru` in eternal *thinking* state.

### 2023-03-22

- Fix `/automation log-satori` (experimental) had no emoji difference renderer registered.
- Fix `user.waifu_stats` failed on saving.
- Add `/stats upgrade` command.
- Add `changelog.md` so later we can have a cool `/about changelog` (?) command.
