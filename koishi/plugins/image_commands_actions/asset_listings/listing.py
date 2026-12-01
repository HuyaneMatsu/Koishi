__all__ = ('TOUHOU_ACTION_ALL',)

from ....plugins_system.touhou_core_v2 import get_touhou_character_by_system_name

from ...image_handling_core import ImageHandlerStatic
from ...user_settings_core import USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU

from .constants import (
    ACTION_TAG_ANGRY, ACTION_TAG_AWOO, ACTION_TAG_BITE, ACTION_TAG_BLUSH, ACTION_TAG_BULLY, ACTION_TAG_CARRY,
    ACTION_TAG_COOK, ACTION_TAG_COSPLAY, ACTION_TAG_CRAZY, ACTION_TAG_CRY, ACTION_TAG_CRY_ON, ACTION_TAG_DANCE,
    ACTION_TAG_DANCE_WITH, ACTION_TAG_DRINK, ACTION_TAG_EAT, ACTION_TAG_FEED, ACTION_TAG_FISH, ACTION_TAG_FLUFF,
    ACTION_TAG_FLUFF_SELF, ACTION_TAG_HANDHOLD, ACTION_TAG_HAPPY, ACTION_TAG_HUG, ACTION_TAG_HUNGRY, ACTION_TAG_KISS,
    ACTION_TAG_KON, ACTION_TAG_KYUN, ACTION_TAG_LAP_SLEEP, ACTION_TAG_LICK, ACTION_TAG_LIKE, ACTION_TAG_MOON,
    ACTION_TAG_MURDER, ACTION_TAG_NOM, ACTION_TAG_NYAN, ACTION_TAG_PAT, ACTION_TAG_PEG, ACTION_TAG_POCKY,
    ACTION_TAG_POCKY_SELF, ACTION_TAG_POINT, ACTION_TAG_POKE, ACTION_TAG_PUSH_DOWN, ACTION_TAG_PYON, ACTION_TAG_RAWR,
    ACTION_TAG_SLEEP, ACTION_TAG_SLEEPY, ACTION_TAG_SMIRK, ACTION_TAG_SMUG, ACTION_TAG_STARE, ACTION_TAG_TICKLE,
    ACTION_TAG_WANTSU, ACTION_TAG_WAVE, ACTION_TAG_WINK
)

aki_minoriko_id = get_touhou_character_by_system_name('aki_minoriko').id
aki_shizuha_id = get_touhou_character_by_system_name('aki_shizuha').id
chen_id = get_touhou_character_by_system_name('chen').id
chiruno_id = get_touhou_character_by_system_name('chiruno').id
clownpiece_id = get_touhou_character_by_system_name('clownpiece').id
daiyousei_id = get_touhou_character_by_system_name('daiyousei').id
doremy_sweet_id = get_touhou_character_by_system_name('doremy_sweet').id
ebisu_eika_id = get_touhou_character_by_system_name('ebisu_eika').id
elis_id = get_touhou_character_by_system_name('elis').id
eternity_larva_id = get_touhou_character_by_system_name('eternity_larva').id
fujiwara_no_mokou_id = get_touhou_character_by_system_name('fujiwara_no_mokou').id
futatsuiwa_mamizou_id = get_touhou_character_by_system_name('futatsuiwa_mamizou').id
goutokuji_mike_id = get_touhou_character_by_system_name('goutokuji_mike').id
hakurei_miko_id = get_touhou_character_by_system_name('hakurei_miko').id
hakurei_reimu_id = get_touhou_character_by_system_name('hakurei_reimu').id
haniyasushin_keiki_id = get_touhou_character_by_system_name('haniyasushin_keiki').id
hata_no_kokoro_id = get_touhou_character_by_system_name('hata_no_kokoro').id
hearn_maribel_id = get_touhou_character_by_system_name('hearn_maribel').id
hieda_no_akyuu_id = get_touhou_character_by_system_name('hieda_no_akyuu').id
hijiri_byakuren_id = get_touhou_character_by_system_name('hijiri_byakuren').id
himekaidou_hatate_id = get_touhou_character_by_system_name('himekaidou_hatate').id
himemushi_momoyo_id = get_touhou_character_by_system_name('himemushi_momoyo').id
hinanawi_tenshi_id = get_touhou_character_by_system_name('hinanawi_tenshi').id
hong_meiling_id = get_touhou_character_by_system_name('hong_meiling').id
horikawa_raiko_id = get_touhou_character_by_system_name('horikawa_raiko').id
hoshiguma_yuugi_id = get_touhou_character_by_system_name('hoshiguma_yuugi').id
houjuu_nue_id = get_touhou_character_by_system_name('houjuu_nue').id
houraisan_kaguya_id = get_touhou_character_by_system_name('houraisan_kaguya').id
ibaraki_kasen_id = get_touhou_character_by_system_name('ibaraki_kasen').id
ibuki_suika_id = get_touhou_character_by_system_name('ibuki_suika').id
iizunamaru_megumu_id = get_touhou_character_by_system_name('iizunamaru_megumu').id
imaizumi_kagerou_id = get_touhou_character_by_system_name('imaizumi_kagerou').id
inaba_tewi_id = get_touhou_character_by_system_name('inaba_tewi').id
inubashiri_momiji_id = get_touhou_character_by_system_name('inubashiri_momiji').id
iwanaga_ariya_id = get_touhou_character_by_system_name('iwanaga_ariya').id
izayoi_sakuya_id = get_touhou_character_by_system_name('izayoi_sakuya').id
joutouguu_mayumi_id = get_touhou_character_by_system_name('joutouguu_mayumi').id
junko_id = get_touhou_character_by_system_name('junko').id
kaenbyou_rin_id = get_touhou_character_by_system_name('kaenbyou_rin').id
kagiyama_hina_id = get_touhou_character_by_system_name('kagiyama_hina').id
kaku_seiga_id = get_touhou_character_by_system_name('kaku_seiga').id
kamishirasawa_keine_id = get_touhou_character_by_system_name('kamishirasawa_keine').id
kasodani_kyouko_id = get_touhou_character_by_system_name('kasodani_kyouko').id
kawashiro_nitori_id = get_touhou_character_by_system_name('kawashiro_nitori').id
kazami_yuuka_id = get_touhou_character_by_system_name('kazami_yuuka').id
kicchou_yachie_id = get_touhou_character_by_system_name('kicchou_yachie').id
kijin_seija_id = get_touhou_character_by_system_name('kijin_seija').id
kirisame_marisa_id = get_touhou_character_by_system_name('kirisame_marisa').id
kishin_sagume_id = get_touhou_character_by_system_name('kishin_sagume').id
koakuma_id = get_touhou_character_by_system_name('koakuma').id
kochiya_sanae_id = get_touhou_character_by_system_name('kochiya_sanae').id
komano_aunn_id = get_touhou_character_by_system_name('komano_aunn').id
komeiji_koishi_id = get_touhou_character_by_system_name('komeiji_koishi').id
komeiji_satori_id = get_touhou_character_by_system_name('komeiji_satori').id
konpaku_youmu_id = get_touhou_character_by_system_name('konpaku_youmu').id
kudamaki_tsukasa_id = get_touhou_character_by_system_name('kudamaki_tsukasa').id
kumoi_ichirin_id = get_touhou_character_by_system_name('kumoi_ichirin').id
kurodani_yamame_id = get_touhou_character_by_system_name('kurodani_yamame').id
kurokoma_saki_id = get_touhou_character_by_system_name('kurokoma_saki').id
lapislazuli_hecatia_id = get_touhou_character_by_system_name('lapislazuli_hecatia').id
letty_whiterock_id = get_touhou_character_by_system_name('letty_whiterock').id
lily_black_id = get_touhou_character_by_system_name('lily_black').id
lily_white_id = get_touhou_character_by_system_name('lily_white').id
lorelei_mystia_id = get_touhou_character_by_system_name('lorelei_mystia').id
luna_child_id = get_touhou_character_by_system_name('luna_child').id
margatroid_alice_id = get_touhou_character_by_system_name('margatroid_alice').id
matara_okina_id = get_touhou_character_by_system_name('matara_okina').id
medicine_melancholy_id = get_touhou_character_by_system_name('medicine_melancholy').id
meira_id = get_touhou_character_by_system_name('meira').id
mishaguji_id = get_touhou_character_by_system_name('mishaguji').id
mitsugashira_enoko_id = get_touhou_character_by_system_name('mitsugashira_enoko').id
miyako_yoshika_id = get_touhou_character_by_system_name('miyako_yoshika').id
mizuhashi_parsee_id = get_touhou_character_by_system_name('mizuhashi_parsee').id
mononobe_no_futo_id = get_touhou_character_by_system_name('mononobe_no_futo').id
morichika_rinnosuke_id = get_touhou_character_by_system_name('morichika_rinnosuke').id
moriya_suwako_id = get_touhou_character_by_system_name('moriya_suwako').id
motoori_kosuzu_id = get_touhou_character_by_system_name('motoori_kosuzu').id
murasa_minamitsu_id = get_touhou_character_by_system_name('murasa_minamitsu').id
nagae_iku_id = get_touhou_character_by_system_name('nagae_iku').id
nazrin_id = get_touhou_character_by_system_name('nazrin').id
nippaku_zanmu_id = get_touhou_character_by_system_name('nippaku_zanmu').id
nishida_satono_id = get_touhou_character_by_system_name('nishida_satono').id
niwatari_kutaka_id = get_touhou_character_by_system_name('niwatari_kutaka').id
okunoda_miyoi_id = get_touhou_character_by_system_name('okunoda_miyoi').id
onozuka_komachi_id = get_touhou_character_by_system_name('onozuka_komachi').id
patchouli_knowledge_id = get_touhou_character_by_system_name('patchouli_knowledge').id
prismriver_lunasa_id = get_touhou_character_by_system_name('prismriver_lunasa').id
prismriver_lyrica_id = get_touhou_character_by_system_name('prismriver_lyrica').id
prismriver_merlin_id = get_touhou_character_by_system_name('prismriver_merlin').id
inaba_udongein_reisen_id = get_touhou_character_by_system_name('inaba_udongein_reisen').id
reiuji_utsuho_id = get_touhou_character_by_system_name('reiuji_utsuho').id
ringo_id = get_touhou_character_by_system_name('ringo').id
rumia_id = get_touhou_character_by_system_name('rumia').id
saigyouji_yuyuko_id = get_touhou_character_by_system_name('saigyouji_yuyuko').id
sariel_id = get_touhou_character_by_system_name('sariel').id
scarlet_flandre_id = get_touhou_character_by_system_name('scarlet_flandre').id
scarlet_remilia_id = get_touhou_character_by_system_name('scarlet_remilia').id
seiran_id = get_touhou_character_by_system_name('seiran').id
sekibanki_id = get_touhou_character_by_system_name('sekibanki').id
shameimaru_aya_id = get_touhou_character_by_system_name('shameimaru_aya').id
shiki_eiki_yamaxanadu_id = get_touhou_character_by_system_name('shiki_eiki_yamaxanadu').id
shinki_id = get_touhou_character_by_system_name('shinki').id
soga_no_tojiko_id = get_touhou_character_by_system_name('soga_no_tojiko').id
son_biten_id = get_touhou_character_by_system_name('son_biten').id
star_sapphire_id = get_touhou_character_by_system_name('star_sapphire').id
sukuna_shinmyoumaru_id = get_touhou_character_by_system_name('sukuna_shinmyoumaru').id
sunny_milk_id = get_touhou_character_by_system_name('sunny_milk').id
tatara_kogasa_id = get_touhou_character_by_system_name('tatara_kogasa').id
teireida_mai_id = get_touhou_character_by_system_name('teireida_mai').id
tenkajin_chiyari_id = get_touhou_character_by_system_name('tenkajin_chiyari').id
tenkyuu_chimata_id = get_touhou_character_by_system_name('tenkyuu_chimata').id
tokiko_id = get_touhou_character_by_system_name('tokiko').id
toramaru_shou_id = get_touhou_character_by_system_name('toramaru_shou').id
toutetsu_yuuma_id = get_touhou_character_by_system_name('toutetsu_yuuma').id
toyosatomimi_no_miko_id = get_touhou_character_by_system_name('toyosatomimi_no_miko').id
tsukumo_benben_id = get_touhou_character_by_system_name('tsukumo_benben').id
tsukumo_yatsuhashi_id = get_touhou_character_by_system_name('tsukumo_yatsuhashi').id
unzan_id = get_touhou_character_by_system_name('unzan').id
usami_renko_id = get_touhou_character_by_system_name('usami_renko').id
usami_sumireko_id = get_touhou_character_by_system_name('usami_sumireko').id
ushizaki_urumi_id = get_touhou_character_by_system_name('ushizaki_urumi').id
wakasagihime_id = get_touhou_character_by_system_name('wakasagihime').id
watatsuki_no_toyohime_id = get_touhou_character_by_system_name('watatsuki_no_toyohime').id
watatsuki_no_yorihime_id = get_touhou_character_by_system_name('watatsuki_no_yorihime').id
wriggle_nightbug_id = get_touhou_character_by_system_name('wriggle_nightbug').id
yagokoro_eirin_id = get_touhou_character_by_system_name('yagokoro_eirin').id
yakumo_ran_id = get_touhou_character_by_system_name('yakumo_ran').id
yakumo_yukari_id = get_touhou_character_by_system_name('yakumo_yukari').id
yamashiro_takane_id = get_touhou_character_by_system_name('yamashiro_takane').id
yasaka_kanako_id = get_touhou_character_by_system_name('yasaka_kanako').id
yomotsu_hisami_id = get_touhou_character_by_system_name('yomotsu_hisami').id
yorigami_joon_id = get_touhou_character_by_system_name('yorigami_joon').id
yorigami_shion_id = get_touhou_character_by_system_name('yorigami_shion').id
yuiman_asama_id = get_touhou_character_by_system_name('yuiman_asama').id

# Source of feeding:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+feeding+
# Page 1 added from rumia + flandre till ringo + seiran

# Source of fluff:
#
# Source 0:
# From my pc actually.
# :KoishiPc:

# Source of hug:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+hug&pid=8840
# 2 page added (from behind_id)

#
# Source 1:
# From my pc actually
# :KoishiPc:

# Source of kiss:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+kiss&pid=2640
# 2 page added (from behind_id)

#
# Source 1:
# From my pc actually.
# :KoishiPc:

# Source of kon:
#
# Source 0:
# From my pc actually.
# :KoishiPc:

# Source of lick:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+licking+&pid=960
# Added: 6 pages (from behind_id)


# Source of like:
#
# Source 0:
# From my pc actually.
# :KoishiPc:

# Source of pat:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+pat+
# Added: all pages (first one is daiyousei solo_id)

#
# Source 1:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+patting
# Added: all (first one is sanae & tsukasa_id)

#
# Source 2:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+patting_head+
# Added: all (first one is kaguya & chen_id)

#
# Source 3:
# Images from my pc
# :KoishiPc:
#
# Source 4:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+headpat+&pid=120
# none added
#
# Notes: There are way more pictures on danbooru_id, over 100 pages_id, which could yield to around 500 images.

# Source of pocky-kiss:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=2girls+pocky_kiss+touhou
# All added

# Source of pocky-kiss-self:
#
# Source 0:
# https://safebooru.org/index.php?page=post&s=list&tags=touhou+pocky+solo
# All added

# Source of tickle:
#
# Source 0:
# From my pc actually.
# :KoishiPc:

# Source of lap_sleep:
#
# Source 0:
# From meiko.
#
# Source 0:
# From my pc actually.
# :KoishiPc:

# Source of stare
#
# Source 0:
# https://danbooru.donmai.us/posts?tags=touhou+staring+&z=5
# Till page 4 I think

TOUHOU_ACTION_ALL = ImageHandlerStatic(USER_SETTINGS_PREFERRED_IMAGE_SOURCE_TOUHOU, None)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219193725947871262/chiruno-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, chiruno_id, chiruno_id,
).with_creator(
    'mikan (manmarumikan)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219199629443203162/flandre-remilia-sakuya-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, scarlet_remilia_id,
).with_character(
    izayoi_sakuya_id,
).with_creator(
    'shimotsuki aoi',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219184783611920424/flandre-rumia-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, rumia_id,
).with_creator(
    'fleuriste',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219191396397875250/flandre-yuuma-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, toutetsu_yuuma_id,
).with_creator(
    'fifiruu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219197486661632030/iku-tenshi-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, nagae_iku_id, hinanawi_tenshi_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219192143508410378/koishi-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, 0, komeiji_koishi_id,
).with_creator(
    'zunusama',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219196416442896445/koishi-feed-0001.png',
).with_action(
    ACTION_TAG_FEED, 0, komeiji_koishi_id,
).with_creator(
    'zunusama',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219186780817850378/marisa-reimu-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'yomogi 9392',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219252027981566052/miko-remilia-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, toyosatomimi_no_miko_id, scarlet_remilia_id,
).with_creator(
    'kochi michikaze',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219259653997723749/reimu-sakuya-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, izayoi_sakuya_id, hakurei_reimu_id,
).with_creator(
    'himadera',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232761508631547914/reisen-youmu-feed-0000.gif',
).with_action(
    ACTION_TAG_FEED, inaba_udongein_reisen_id, konpaku_youmu_id,
).with_creator(
    'evandragon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219261244368883722/ringo-seiran-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, seiran_id, ringo_id,
).with_creator(
    'chamaruku',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219189215674499072/sakuya-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, izayoi_sakuya_id, 0,
).with_creator(
    'ari don',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1219183800043569203/youmu-yuyuko-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, konpaku_youmu_id, saigyouji_yuyuko_id,
).with_creator(
    'dodooo (rully ernandooo_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207953432472985600/chen-mamizou-orin-fluff-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, futatsuiwa_mamizou_id),
    (ACTION_TAG_FLUFF, kaenbyou_rin_id, futatsuiwa_mamizou_id),
).with_creator(
    'rokunen',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207956050775646208/chen-ran-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'weee (raemz)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207956374655471616/chen-ran-fluff-0001.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'hihachi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207956871412195348/chen-ran-fluff-0002.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'kyuubi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207957439014641704/chen-ran-fluff-0003.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'emia (castilla)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207957777176334396/chen-ran-fluff-0004.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'kamiya tomoe',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207959805059145778/chen-ran-fluff-0005.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, yakumo_ran_id, chen_id),
).with_creator(
    'ai takurou',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1207966320046374932/chen-ran-fluff-0006.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'ibarashiro natou',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208512711009370182/chen-ran-fluff-0007.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creators(
    'kakao (chocolate land_id)', 'okoge senbei',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208513375269814322/chen-ran-fluff-0008.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'peachems (gemu)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208514001483595776/chen-ran-fluff-0009.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'fuuga (perv rsity_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208514002322460732/chen-ran-fluff-0010.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'emia',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208514911664082964/chen-ran-fluff-0011.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'sasakura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208514912012476546/chen-ran-fluff-0012.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'ohyo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208515752605261844/chen-ran-fluff-0013.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'nonaka',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208515753079476314/chen-ran-fluff-0014.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'yukitarou (awamori)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208517062847111268/chen-ran-fluff-0016.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'inoe (noie)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208517897429848074/chen-ran-fluff-0017.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'asakura haru',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208517898130427984/chen-ran-fluff-0018.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'niiya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208518589284614214/chen-ran-fluff-0019.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'natsuk',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208518589645062244/chen-ran-fluff-0020.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'takamoto akisa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208521042444812360/chen-ran-fluff-0021.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'grimoire-may',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208521673683378246/chen-ran-fluff-0022.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'meeko',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208521824732848168/chen-ran-fluff-0023.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'orga (pixiv) / organ ,,'
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208521825345347686/chen-ran-fluff-0024.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'alu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208521825794134016/chen-ran-fluff-0025.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_creator(
    'aosaki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208522869303152730/chen-ran-reimu-fluff-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, hakurei_reimu_id, yakumo_ran_id),
).with_creator(
    'mumumu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208528070341042186/chen-ran-reimu-fluff-0001.png',
).with_action(
    ACTION_TAG_FLUFF, hakurei_reimu_id, yakumo_ran_id,
).with_character(
    chen_id,
).with_creator(
    'yanazuki',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208708292050681906/chen-ran-yukari-fluff-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, yakumo_ran_id, chen_id),
).with_creator(
    'nanana (chicken union_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1236212795406553108/chen-ran-yukari-fluff-hug-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id),
    (ACTION_TAG_HUG, yakumo_ran_id, chen_id),
).with_creator(
    'nupeya',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208709815145070632/chen-ran-yukari-fluff-0002.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'mow (momom)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1236212960125390898/chen-ran-yukari-fluff-poke-0003.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_POKE, yakumo_yukari_id, chen_id),
).with_creator(
    'yuugo (atmosphere)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208714921035038761/chen-ran-yukari-fluff-0004.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id),
).with_creator(
    'kani nyan',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208715748193599558/chen-ran-yukari-fluff-0005.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_character(
    chen_id,
).with_creator(
    'pudding (skymint 028)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208718306484158494/chen-ran-yukari-fluff-0006.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id),
).with_creator(
    'akuroporisu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208718866419679262/chen-ran-yukari-fluff-0007.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'kurot',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208719196767125564/chen-ran-yukari-fluff-0008.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_character(
    chen_id,
).with_creator(
    'coco',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208719820321857597/chen-ran-yukari-fluff-0009.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'poncho',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208720609643728936/chen-ran-yukari-fluff-0010.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'tenpura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208720856487039056/chen-ran-yukari-fluff-0011.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, yakumo_yukari_id, chen_id),
).with_creator(
    'kawanabe',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208721349615423528/chen-ran-yukari-fluff-0012.png',
).with_actions(
    (ACTION_TAG_FLUFF, chen_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id),
).with_creator(
    'kirisita',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208721705846185994/chen-ran-yukari-fluff-0013.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'sasuke (sasuke no sato_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208722034687873034/chen-ran-yukari-fluff-0014.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'mikashimo / mikasimo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208722399231606784/hijiri-kyouko-mamizou-murasa-nue-fluff-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, kasodani_kyouko_id, futatsuiwa_mamizou_id),
    (ACTION_TAG_FLUFF, murasa_minamitsu_id, futatsuiwa_mamizou_id),
).with_characters(
    houjuu_nue_id,
    hijiri_byakuren_id,
).with_creator(
    'urin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208723469928235008/kagerou-momiji-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, imaizumi_kagerou_id, inubashiri_momiji_id,
).with_creator(
    'urin',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208724082846203955/kagerou-wakasagihime-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, wakasagihime_id, imaizumi_kagerou_id,
).with_creator(
    'ryuuichi (f dragon_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208725021007286362/kaguya-tewi-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, houraisan_kaguya_id, inaba_tewi_id,
).with_creator(
    'anaguma (regret party_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208726099929075762/keine-mokou-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'newbokk',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208727149196869652/kokoro-mamizou-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, hata_no_kokoro_id, futatsuiwa_mamizou_id,
).with_creator(
    'mofu mofu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208727681626017792/kyouko-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, 0, kasodani_kyouko_id,
).with_creator(
    'hammer (sunset beach_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208729217429282866/kyouko-mamizou-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, kasodani_kyouko_id, futatsuiwa_mamizou_id,
).with_creators(
    'doku corne', 'poikoro',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208729874840289370/kyouko-parsee-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, mizuhashi_parsee_id, kasodani_kyouko_id,
).with_creator(
    'cato (monocatienus)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208730754931236885/kyouko-sanae-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, kochiya_sanae_id, kasodani_kyouko_id,
).with_creator(
    'suzushiro yukari',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294601987274440816/ran-satono-tmai-fluff-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, teireida_mai_id, yakumo_ran_id),
    (ACTION_TAG_FLUFF, nishida_satono_id, yakumo_ran_id),
).with_creator(
    'itatatata',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208733428623745054/mamizou-nue-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, houjuu_nue_id, futatsuiwa_mamizou_id,
).with_creator(
    'kiwitan',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208732945750425640/mamizou-nue-fluff-0001.png',
).with_action(
    ACTION_TAG_FLUFF, houjuu_nue_id, futatsuiwa_mamizou_id,
).with_creator(
    'unime seaflower',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208734747254071336/mamizou-reimu-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, hakurei_reimu_id, futatsuiwa_mamizou_id,
).with_creator(
    'shirane koitsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223563583024136202/megumu-tsukasa-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, iizunamaru_megumu_id, kudamaki_tsukasa_id,
).with_creator(
    'meimaru inuchiyo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208735420377202759/momiji-sumireko-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, usami_sumireko_id, inubashiri_momiji_id,
).with_creator(
    'kutsuki kai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208735906802962492/nazrin-reimu-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, hakurei_reimu_id, nazrin_id,
).with_creator(
    'mochizuki ado',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208736565522599956/nazrin-sanae-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, kochiya_sanae_id, nazrin_id,
).with_creator(
    'ichimi',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1209026357812531240/ran-yukari-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'maszom',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208737577067089950/ran-yukari-fluff-0001.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'sirousagi0414',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208737577704882246/ran-yukari-fluff-0002.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'masanaga (tsukasa)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208737578229039186/ran-yukari-fluff-0003.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'makarori',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208737578816249876/ran-yukari-fluff-0004.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'peroponesosu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223565656734306335/ran-yukari-fluff-0005.png',
).with_action(
    ACTION_TAG_FLUFF, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'R O T O N',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208739850895753286/reisen-tewi-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, inaba_udongein_reisen_id, inaba_tewi_id,
).with_creator(
    'tsukimirin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223566216367443978/rumia-tewi-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, rumia_id, inaba_tewi_id,
).with_creator(
    'furim',
)


TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232754036675973281/alice-shinki-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, shinki_id, margatroid_alice_id,
).with_creator(
    'hiyaya (kochi michikaze_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223583582220456029/chen-ran-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_ran_id, chen_id,
).with_creator(
    'miiko (somnolent)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232755638321545246/chen-ran-hug-0001.png',
).with_actions(
    (ACTION_TAG_HUG, chen_id, yakumo_ran_id),
    (ACTION_TAG_HUG, yakumo_ran_id, chen_id),
).with_creator(
    'kalmia495',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220328524653793303/chen-ran-yukari-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, chen_id, yakumo_ran_id),
    (ACTION_TAG_HUG, yakumo_ran_id, yakumo_ran_id),
).with_creator(
    'coco',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220266946021556254/eirin-kaguya-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, houraisan_kaguya_id, yagokoro_eirin_id,
).with_creator(
    'mosuke',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220443739642662952/eirin-reisen-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yagokoro_eirin_id, inaba_udongein_reisen_id,
).with_creator(
    'rokuwata tomoe',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223584864469778442/flandre-koishi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'fkey',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220448035662987264/flandre-marisa-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, kirisame_marisa_id,
).with_creator(
    'suzuho',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220451292103577620/flandre-marisa-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, scarlet_flandre_id,
).with_creator(
    'mikage',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220452861675176106/flandre-marisa-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, scarlet_flandre_id,
).with_creator(
    'shindo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220265826171617350/flandre-remilia-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id),
    (ACTION_TAG_HUG, scarlet_remilia_id, scarlet_flandre_id),
).with_creator(
    'kamumiya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220449089473482762/flandre-remilia-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'nishiuri',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220450482544316466/flandre-remilia-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'kou 2008',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223871834794102804/hijiri-nue-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, hijiri_byakuren_id, houjuu_nue_id),
    (ACTION_TAG_HUG, houjuu_nue_id, hijiri_byakuren_id),
).with_creator(
    'sheya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220445835314204672/kaguya-mokou-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, houraisan_kaguya_id, fujiwara_no_mokou_id,
).with_creator(
    'ayakashi (monkeypanch)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220331527884378162/kaguya-tewi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, houraisan_kaguya_id, inaba_tewi_id,
).with_creator(
    'yuta (ricochetsmain)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220444261405954048/kanako-suwako-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, moriya_suwako_id, yasaka_kanako_id,
).with_creators(
    'amaya enaka', 'tentani',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223719258941292696/keiki-mayumi-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, haniyasushin_keiki_id, joutouguu_mayumi_id),
    (ACTION_TAG_HUG, joutouguu_mayumi_id, haniyasushin_keiki_id),
).with_creator(
    'biyon',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220447468173656166/keine-mokou-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kamishirasawa_keine_id, fujiwara_no_mokou_id),
    (ACTION_TAG_HUG, fujiwara_no_mokou_id, kamishirasawa_keine_id),
).with_creator(
    'shinoasa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223721535311974400/koishi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_koishi_id,
).with_editor(
    'shan',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223601016079912991/koishi-kokoro-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, komeiji_koishi_id, hata_no_kokoro_id),
    (ACTION_TAG_HUG, hata_no_kokoro_id, komeiji_koishi_id),
).with_creator(
    'tada no nasu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223602190455934976/koishi-kokoro-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'sorani (kaeru0768)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223603074053046302/koishi-kokoro-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'kawayabug',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223710267503022131/koishi-kokoro-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'sekisei (superego51)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223724567067889825/koishi-okuu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, komeiji_koishi_id,
).with_creator(
    'rakucat',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223720362240512050/koishi-orin-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, kaenbyou_rin_id,
).with_creator(
    'asameshi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223585164102209576/koishi-reimu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, hakurei_reimu_id,
).with_creator(
    'inuno rakugaki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220265214897950720/koishi-satori-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'shino (eefy)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220269573971120189/koishi-satori-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'iori yakatabako',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223585980855091261/koishi-satori-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'tomobe kinuko',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223587363779776614/koishi-satori-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'tsune (tune)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223600484682825879/koishi-satori-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    '999 (hansode)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232757559597989908/koishi-satori-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'senzaicha kasukadoki',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220261434416693308/marisa-reimu-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'haru aki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220446460278083604/marisa-reimu-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'futaba miwa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223717761398607902/marisa-reimu-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'mukkushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223717960275984384/marisa-reimu-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'piyokichi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220451881143242842/marisa-yuuka-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, kazami_yuuka_id,
).with_creator(
    'discharge cycle',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223871067202785291/murasa-nue-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, houjuu_nue_id, murasa_minamitsu_id,
).with_creator(
    'yuuna (yy12)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223871067584598016/murasa-nue-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, murasa_minamitsu_id, houjuu_nue_id,
).with_creator(
    'soiri (us)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223571617431420969/nue-okuu-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, houjuu_nue_id, reiuji_utsuho_id),
    (ACTION_TAG_HUG, reiuji_utsuho_id, houjuu_nue_id),
).with_creator(
    'shiny shinx',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878125096538122/okuu-orin-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'miata (miata8674)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878125415563334/okuu-orin-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223879720219840542/okuu-orin-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, kaenbyou_rin_id, reiuji_utsuho_id,
).with_creator(
    'yukihiko (sky sleep_id)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878126283526164/okuu-orin-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'toutenkou',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878127017787502/okuu-orin-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'shiromoru (yozakura_rety)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878127520841828/okuu-orin-hug-0005.png',
).with_actions(
    (ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id),
    (ACTION_TAG_HUG, kaenbyou_rin_id, reiuji_utsuho_id),
).with_creator(
    'toutenkou',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878128037003274/okuu-orin-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'ruu (tksymkw)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223878128586195034/okuu-orin-hug-0007.png',
).with_action(
    ACTION_TAG_HUG, kaenbyou_rin_id, reiuji_utsuho_id,
).with_creator(
    'toutenkou',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220327756517212202/reimu-yukari-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_yukari_id, hakurei_reimu_id,
).with_creator(
    'murasaki kajima',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220330697470775296/reisen-tewi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'yuuki tatsuya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220329396536217600/remilia-sakuya-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, scarlet_remilia_id, izayoi_sakuya_id,
).with_creator(
    'koto (colorcube)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223588897133695046/remilia-satori-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_remilia_id, komeiji_satori_id),
    (ACTION_TAG_HUG, komeiji_satori_id, scarlet_remilia_id),
).with_creator(
    'eringi (rmrafrn)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232756624452616335/remilia-satori-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, komeiji_satori_id, scarlet_remilia_id,
).with_creator(
    'kameyan',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220450004808896513/youmu-yukari-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_yukari_id, konpaku_youmu_id,
).with_creator(
    'ukyo rst',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220252970327736340/alice-marisa-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, margatroid_alice_id, kirisame_marisa_id,
).with_creators(
    'daken', 'jingo kajiki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220258995626049587/alice-marisa-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, margatroid_alice_id, kirisame_marisa_id),
    (ACTION_TAG_KISS, kirisame_marisa_id, margatroid_alice_id),
).with_creator(
    'matyinging',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220252166154092545/aya-reisen-tewi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, inaba_tewi_id, inaba_udongein_reisen_id,
).with_character(
    shameimaru_aya_id,
).with_creator(
    'akagi akemi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223888294618599465/aya-hatate-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, shameimaru_aya_id, himekaidou_hatate_id),
    (ACTION_TAG_KISS, himekaidou_hatate_id, shameimaru_aya_id),
).with_creator(
    'bmkro',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223887385968775209/chen-nue-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, houjuu_nue_id, chen_id,
).with_creator(
    'ishikkoro',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220259663019376692/eirin-kaguya-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, yagokoro_eirin_id, houraisan_kaguya_id),
    (ACTION_TAG_KISS, houraisan_kaguya_id, yagokoro_eirin_id),
).with_creator(
    'aw',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220256917948203069/eirin-reisen-youmu-yuyuko-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, konpaku_youmu_id, inaba_udongein_reisen_id,
).with_characters(
    yagokoro_eirin_id,
    saigyouji_yuyuko_id,
).with_creator(
    'Yóu yá yīn gōng / 由芽音功',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220101427360169984/flandre-koishi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'calpis118 / Lpis26',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223985953228591168/flandre-koishi-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'dorowa (drawerslove)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223985953857867787/flandre-koishi-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'sorani (kaeru0768)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232740729609261066/flandre-koishi-kiss-0003.png',
).with_action(
    ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'sorani (kaeru0768)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232740729944674345/flandre-koishi-kiss-0004.png',
).with_actions(
    (ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'sorani (kaeru0768)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232740730292666368/flandre-koishi-kiss-0005.png',
).with_actions(
    (ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'busuneko',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223978928780083331/flandre-meiling-remilia-sakuya-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, izayoi_sakuya_id,
).with_characters(
    scarlet_flandre_id,
    hong_meiling_id,
).with_creator(
    'doofuf',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220251342149390427/kaguya-mokou-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, houraisan_kaguya_id, fujiwara_no_mokou_id,
).with_creator(
    'toobane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220255801436930078/kanako-sanae-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, yasaka_kanako_id, kochiya_sanae_id,
).with_creator(
    'inaba',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220254791570292898/kanako-sanae-sawuko-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, yasaka_kanako_id, moriya_suwako_id),
    (ACTION_TAG_KISS, moriya_suwako_id, kochiya_sanae_id),
).with_creator(
    'orz (kagewaka)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232738040825512047/kasen-komachi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, ibaraki_kasen_id, onozuka_komachi_id,
).with_creator(
    'harusame (unmei no ikasumi_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232735515577684079/keine-mokou-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'harusame (unmei no ikasumi_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223989690118570044/koishi-kokoro-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'ajia (otya3039)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223989691016155156/koishi-kokoro-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, hata_no_kokoro_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223989691334918185/koishi-kokoro-kiss-0003.png',
).with_actions(
    (ACTION_TAG_KISS, komeiji_koishi_id, hata_no_kokoro_id),
    (ACTION_TAG_KISS, hata_no_kokoro_id, komeiji_koishi_id),
).with_creator(
    'kiryuu soma',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223989691770994718/koishi-kokoro-kiss-0004.png',
).with_actions(
    (ACTION_TAG_KISS, komeiji_koishi_id, hata_no_kokoro_id),
    (ACTION_TAG_KISS, hata_no_kokoro_id, komeiji_koishi_id),
).with_creator(
    'fub (fubimanji)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223986286961098887/koishi-satori-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'Narumi / 鳴海',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223986287342653590/koishi-satori-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'littlecloudie',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232736399153954966/mamizou-ran-kisss-0000.png',
).with_action(
    ACTION_TAG_KISS, yakumo_ran_id, futatsuiwa_mamizou_id,
).with_creator(
    're ghotion',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232741928832073825/maribel-renko-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, hearn_maribel_id, usami_renko_id,
).with_creator(
    'Echigo yaya / 越後やや',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220250378562703371/marisa-patchouli-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, patchouli_knowledge_id),
    (ACTION_TAG_KISS, patchouli_knowledge_id, kirisame_marisa_id),
).with_creator(
    'venusgenetrix',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220247261976592494/marisa-reimu-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'sorairo porin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232744135073468416/marisa-reimu-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220255012069048320/marisa-sakuya-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, izayoi_sakuya_id,
).with_creator(
    'seita',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220257838161461308/meiling-sakuya-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'panmi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223882100516720660/murasa-nue-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, murasa_minamitsu_id, houjuu_nue_id,
).with_creator(
    'soiri (us)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223886680151298048/okuu-orin-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creators(
    'isaki (gomi)', 'serio (columns)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223886681049006100/okuu-orin-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'fukaiton',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223889656362569728/orin-reimu-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, kaenbyou_rin_id, hakurei_reimu_id,
).with_creator(
    'kiri futoshi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232746386378719242/parsee-satori-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, komeiji_satori_id, mizuhashi_parsee_id,
).with_creator(
    'ootsuki wataru',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223976841182707762/ran-yukari-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'masanaga (tsukasa)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223976842025767014/ran-yukari-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, yakumo_ran_id, yakumo_yukari_id),
    (ACTION_TAG_KISS, yakumo_yukari_id, yakumo_ran_id),
).with_creator(
    'masanaga (tsukasa)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223978271197237308/remilia-sakuya-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, izayoi_sakuya_id,
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223982249142386719/remilia-satori-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, komeiji_satori_id,
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220248539096027136/rinnosuke-sakuya-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, morichika_rinnosuke_id, izayoi_sakuya_id,
).with_creator(
    'lenahc',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223980216804835360/suika-yukari-yuyuko-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, yakumo_yukari_id, saigyouji_yuyuko_id),
    (ACTION_TAG_KISS, saigyouji_yuyuko_id, yakumo_yukari_id),
).with_character(
    ibuki_suika_id,
).with_creator(
    'baozishark',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223982548124831885/yukari-yuyuko-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, yakumo_yukari_id, saigyouji_yuyuko_id),
    (ACTION_TAG_KISS, saigyouji_yuyuko_id, yakumo_yukari_id),
).with_creator(
    'minust',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149989579538038814/junko-kon-0000.png',
).with_action(
    ACTION_TAG_KON, junko_id, 0,
).with_creator(
    'moneti (daifuku) / monety / もねてぃ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1150000049749774397/junko-kon-0001.png',
).with_action(
    ACTION_TAG_KON, junko_id, 0,
).with_creator(
    'teoi (good chaos_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1150000366818168902/junko-kon-0002.png',
).with_action(
    ACTION_TAG_KON, junko_id, 0,
).with_creator(
    'musteflott419',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149991612550754344/kagerou-kon-0000.png',
).with_action(
    ACTION_TAG_KON, imaizumi_kagerou_id, 0,
).with_creator(
    'haruirokomici / もりのくろやぎ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149991612945010718/kagerou-kon-0001.png',
).with_action(
    ACTION_TAG_KON, imaizumi_kagerou_id, 0,
).with_creator(
    'misoshiru / みそしる',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149989580406259793/momiji-kon-0000.png',
).with_action(
    ACTION_TAG_KON, inubashiri_momiji_id, 0,
).with_creator(
    'hukahire0120',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149989580792139836/momiji-kon-0001.png',
).with_action(
    ACTION_TAG_KON, inubashiri_momiji_id, 0,
).with_creator(
    'risiyun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149989581555507320/momiji-kon-0002.png',
).with_action(
    ACTION_TAG_KON, inubashiri_momiji_id, 0,
).with_creator(
    'miyabiii oekaki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1150001216277971014/orin-tsukasa-kon-0000.png',
).with_actions(
    (ACTION_TAG_KON, kaenbyou_rin_id, 0),
    (ACTION_TAG_KON, kudamaki_tsukasa_id, 0),
).with_creator(
    'chups',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990026420162672/ran-kon-0000.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'cube85',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990026868965466/ran-kon-0001.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'asutoro (s--t) / あすとろ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990027191931000/ran-kon-0002.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'amano hagoromo / アマノ羽衣',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990027581984798/ran-kon-0003.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'tsuru (nekopanchi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990027938517075/ran-kon-0004.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'raian macaroni',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990028253073418/ran-kon-0005.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'saki (14793221)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990028676710440/ran-kon-0006.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'gokuu (acoloredpencil) / ごくう',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990029196808253/ran-kon-0007.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'koto (shiberia39) / 牧葉',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990041981042718/ran-kon-0008.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'qqqrinkappp / Rinka',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990042358513714/ran-kon-0009.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'maka (user rryf2748) / maka',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990042715045888/ran-kon-0010.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'deal360acv',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990043843297320/ran-kon-0011.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'sarasadou dan / 更紗灯弾',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1153368835492155532/ran-kon-0012.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'rin falcon / ファルケン',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1163130820509311136/ran-kon-0013.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'ashi / あ氏',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1163130820970692708/ran-kon-0014.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'qqqrinkappp / Rinka',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1163130821553692773/ran-kon-0015.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'safutsuguon / さふ亞おん',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1182991439857188915/ran-kon-0016.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'vivo / vivoさん！',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495169702645810/ran-kon-0017.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'ananna0031 / あんチャソ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495170411466762/ran-kon-0018.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'sarasadou dan / 更紗灯弾',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495171413913620/ran-kon-0019.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'suwaneko / すわ猫',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495171988541470/ran-kon-0020.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'deetamu / で～たむ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495172286328842/ran-kon-0021.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'kaiza1130 / カイザ閣下',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495173372661780/ran-kon-0022.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'masanaga / 政長',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495174018568223/ran-kon-0023.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'surumeri / するめり',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1183495174534475907/ran-kon-0024.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'kawayabug / かわやばぐ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1201178154455289856/ran-kon-0025.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'nyong nyong',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1206154952599281734/ran-kon-0026.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'alto2019',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1201619756164325626/ran-kon-0027.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'mirufui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1201619756873166969/ran-kon-0028.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'kanaria (bocmn)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1201985356954878002/ran-kon-0029.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'nekurodayo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1201985357546262618/ran-kon-0030.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'matsukuzu',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1201985358494191706/ran-kon-0031.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'gokuu / ごくう',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1205981665374109816/ran-kon-0032.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'kiritanpo117',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1213440394717691934/ran-kon-0033.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'kakone',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232772387989225522/ran-kon-0034.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'neko bocchi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990400476598332/tsukasa-kon-0000.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'asuzemu / あすぜむ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990400849887323/tsukasa-kon-0001.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990401160269884/tsukasa-kon-0002.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'formicid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990401483227158/tsukasa-kon-0003.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'sen (daydream 53 / センチョリス)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990401902661713/tsukasa-kon-0004.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'harakune (mugennero) / ハラクネ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990402405974116/tsukasa-kon-0005.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990402921865286/tsukasa-kon-0006.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'yuha (kanayuzu611) / 柚葉',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990403337113640/tsukasa-kon-0007.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'mizore arius / 薄氷 霙',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990403706208276/tsukasa-kon-0008.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'mame komari / まめ助',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990404117241947/tsukasa-kon-0009.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'lennonrine / レノン',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990425449472111/tsukasa-kon-0010.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'e sdss / 墨山スイ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990425902452746/tsukasa-kon-0011.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'yoriteruru / 依神てるぽ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990426296729610/tsukasa-kon-0012.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'mizore arius / 薄氷 霙',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990426699370639/tsukasa-kon-0013.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'qqqrinkappp / Rinka',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990427068481536/tsukasa-kon-0014.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'neko mata / ぢょん',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990427513069568/tsukasa-kon-0015.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'tantalum / タンタル',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990427877969960/tsukasa-kon-0016.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'toku kekakewanko / 葉鶏(ばとり)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990428351930409/tsukasa-kon-0017.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'nemachi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1160533157175623680/tsukasa-kon-0018.gif',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'furumero',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1160533130772480020/tsukasa-kon-0019.gif',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'gyouza',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1191083310911336520/tsukasa-kon-0020.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'makita (vector1525)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223570385669460088/tsukasa-kon-0021.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'mizore arius',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232772388421111870/tsukasa-kon-0022.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'chunjiu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242171305176858624/ran-tsukasa-cosplay-kon-0000.png',
).with_actions(
    (ACTION_TAG_COSPLAY, kudamaki_tsukasa_id, yakumo_ran_id),
    (ACTION_TAG_KON, kudamaki_tsukasa_id, 0),
).with_creator(
    'fe (tetsu)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242171305688825917/ran-tsukasa-cosplay-kon-0001.png',
).with_actions(
    (ACTION_TAG_COSPLAY, kudamaki_tsukasa_id, yakumo_ran_id),
    (ACTION_TAG_KON, kudamaki_tsukasa_id, 0),
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1149990428771356723/youmu-kon-0000.png',
).with_action(
    ACTION_TAG_KON, konpaku_youmu_id, 0,
).with_creator(
    'momomaron / ももまろん',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220249768958103623/alice-marisa-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'pman',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220456643746332732/alice-marisa-lick-0001.png',
).with_action(
    ACTION_TAG_LICK, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'alm',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220457105983668334/alice-marisa-lick-0002.png',
).with_action(
    ACTION_TAG_LICK, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'nanase nao',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220461916850229328/alice-marisa-lick-0003.png',
).with_action(
    ACTION_TAG_LICK, margatroid_alice_id, kirisame_marisa_id,
).with_creator(
    'imokototaisi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220465512753135636/alice-marisa-lick-0004.png',
).with_action(
    ACTION_TAG_LICK, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'yatomi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220472322280919040/alice-marisa-lick-0005.png',
).with_action(
    ACTION_TAG_LICK, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'yoglasses',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220454403929145384/alice-sakuya-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, izayoi_sakuya_id, margatroid_alice_id,
).with_creator(
    'sen\'yuu yuuji',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220459457910280282/aya-momiji-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'arashiya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1437020485765435484/chen-orin-handhold-lick-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chen_id, kaenbyou_rin_id),
    (ACTION_TAG_LICK, chen_id, kaenbyou_rin_id),
).with_creator(
    'masanaga (tsukasa)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220464815160692746/chiruno-letty-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, chiruno_id, letty_whiterock_id,
).with_creator(
    'hirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220466426335203470/flandre-marisa-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, scarlet_flandre_id, kirisame_marisa_id,
).with_creator(
    'manekinukotei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220455885781074060/keine-mokou-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'unabara misumi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220469241799774358/kogasa-sanae-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, kochiya_sanae_id, tatara_kogasa_id,
).with_creator(
    'ichimi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220457675918409738/kogasa-yuuka-wriggle-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, tatara_kogasa_id, kazami_yuuka_id,
).with_character(
    wriggle_nightbug_id,
).with_creator(
    'kong xian',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220471608511303720/koishi-satori-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, komeiji_koishi_id, komeiji_satori_id,
).with_creators(
    'eromame', 'saya26',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220473492307316858/koishi-satori-lick-0001.png',
).with_action(
    ACTION_TAG_LICK, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'kuromari (runia)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220468448606294146/marisa-orin-reimu-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, kaenbyou_rin_id, hakurei_reimu_id,
).with_character(
    kirisame_marisa_id,
).with_creator(
    'nakatani',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220474336243089508/marisa-yukari-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, yakumo_yukari_id, kirisame_marisa_id,
).with_creator(
    'torinone',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220463488355532881/orin-satori-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, kaenbyou_rin_id, komeiji_satori_id,
).with_creator(
    'toobane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220460308708069547/parsee-yuugi-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, hoshiguma_yuugi_id, mizuhashi_parsee_id,
).with_creator(
    'atoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220462891749347389/ran-yukari-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, yakumo_ran_id, yakumo_yukari_id,
).with_creator(
    'ayase hazuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220473197837942905/reisen-tewi-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'kisaragiya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220470441496285246/reisen-youmu-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, inaba_udongein_reisen_id, konpaku_youmu_id,
).with_creator(
    'akachuu no gema',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220458555795050646/rumia-youmu-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, rumia_id, konpaku_youmu_id,
).with_creator(
    'hinoryu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220467953930342521/youmu-yuyuko-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'k0n3k0',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220475197010739260/youmu-yuyuko-lick-0001.png',
).with_action(
    ACTION_TAG_LICK, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'nyorumachi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220471071661232168/yukari-yuyuko-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, saigyouji_yuyuko_id, yakumo_yukari_id,
).with_creator(
    'yoicha',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666130706665492/eiki-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, shiki_eiki_yamaxanadu_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666256401829981/eirin-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, yagokoro_eirin_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666256879718471/eirin-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, yagokoro_eirin_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666397661794335/futatsuiwa-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, futatsuiwa_mamizou_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666583289106442/hisami-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, yomotsu_hisami_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666583880368218/hisami-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, yomotsu_hisami_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294666824138362972/iku-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, nagae_iku_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667045283172486/junko-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667045924769882/junko-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667046335942739/junko-like-0002.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667286711631872/junko-like-0003.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
).with_creator(
    'fuantei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667380479234069/kasen-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, ibaraki_kasen_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667485211005038/kogasa-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, tatara_kogasa_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667595533914234/koishi-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, komeiji_koishi_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667705722470460/miko-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, toyosatomimi_no_miko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667830460940288/nitori-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, kawashiro_nitori_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294667943778586644/nue-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, houjuu_nue_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668041728295117/rinnosuke-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, morichika_rinnosuke_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668147466436628/okina-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, matara_okina_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668238575239209/okuu-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, reiuji_utsuho_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668366794985514/ran-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_ran_id,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668488505561098/ran-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_ran_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668581237424230/rumia-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, rumia_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668686778433616/seiga-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, kaku_seiga_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294668813371048016/seiga-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, kaku_seiga_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947230595158068/tewi-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, inaba_tewi_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669032347402291/yukari-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669356604588084/yukari-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669356982341642/yukari-like-0002.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669357498236940/yukari-like-0003.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669357997101149/yukari-like-0004.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669358601343047/yukari-like-0005.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669358970437734/yukari-like-0006.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669359519629442/yukari-like-0007.png',
).with_action(
    ACTION_TAG_LIKE, 0, yakumo_yukari_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294669359851245709/yukari-yuyuko-like-0000.png',
).with_actions(
    (ACTION_TAG_LIKE, 0, yakumo_yukari_id),
    (ACTION_TAG_LIKE, 0, saigyouji_yuyuko_id),
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294670912427397241/yuuka-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, kazami_yuuka_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294671054530150450/yuuka-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, kazami_yuuka_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294676825221369887/yuyuko-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, saigyouji_yuyuko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294676826064687144/yuyuko-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, saigyouji_yuyuko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294676826534314035/yuyuko-like-0002.png',
).with_action(
    ACTION_TAG_LIKE, 0, saigyouji_yuyuko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294676827121389568/yuyuko-like-0003.png',
).with_action(
    ACTION_TAG_LIKE, 0, saigyouji_yuyuko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220485700319838328/alice-reimu-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, margatroid_alice_id, hakurei_reimu_id,
).with_creator(
    'natsuk',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220478088601800714/aya-momiji-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'yurusuke',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220484187769798676/aya-momiji-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'sao (0060)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220487826039246959/chen-ran-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, yakumo_ran_id, chen_id,
).with_creator(
    'yudofu',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220490334103011420/chen-ran-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, yakumo_ran_id, chen_id,
).with_creator(
    'shirosato',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223524331145924648/chen-ran-pat-0002.png',
).with_action(
    ACTION_TAG_PAT, yakumo_ran_id, chen_id,
).with_creator(
    'Shimizu Pemu / 清水ペム',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232760095473930290/chen-ran-pat-0003.png',
).with_action(
    ACTION_TAG_PAT, yakumo_ran_id, chen_id,
).with_creator(
    'chahan (fried rice0614)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223527236238442597/chiurno-pat-0000.gif',
).with_action(
    ACTION_TAG_PAT, 0, chiruno_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220491614573826058/clownpiece-hecatia-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, lapislazuli_hecatia_id, clownpiece_id,
).with_creator(
    'ori (yellow duckling_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220478887054540800/dai-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, daiyousei_id,
).with_creator(
    'kenntairui / kirino souya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223307489181958335/flandre-hmiko-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, hakurei_miko_id, scarlet_flandre_id,
).with_creator(
    'yagami (mukage)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220484865745621012/hatate-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, himekaidou_hatate_id,
).with_creator(
    'gaoo (frpjx283)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220499155844337774/hijiri-kyouko-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, hijiri_byakuren_id, kasodani_kyouko_id,
).with_creator(
    'mikan imo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220490545772888124/hijiri-nue-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, hijiri_byakuren_id, houjuu_nue_id,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220483214452457572/hina-parsee-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, kagiyama_hina_id, mizuhashi_parsee_id,
).with_creator(
    'enkoko',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223307488863060008/hmiko-reimu-yukari-pat-0000.png',
).with_actions(
    (ACTION_TAG_PAT, hakurei_miko_id, hakurei_reimu_id),
    (ACTION_TAG_PAT, yakumo_yukari_id, hakurei_reimu_id),
).with_creator(
    'aosiro-michi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220490850174243016/kaguya-reisen-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, houraisan_kaguya_id, inaba_udongein_reisen_id,
).with_creator(
    'milfy oira',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220481124992552980/keine-mokou-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'rain lan',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223527844140027904/koishi-orin-satori-pat-0000.gif',
).with_actions(
    (ACTION_TAG_PAT, komeiji_satori_id, komeiji_koishi_id),
    (ACTION_TAG_PAT, komeiji_koishi_id, kaenbyou_rin_id),
).with_creator(
    'satori suki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223311829128839269/koishi-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, komeiji_koishi_id,
).with_creator(
    'Narumi / 鳴海',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223522925756416000/koishi-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, 0, komeiji_koishi_id,
).with_creator(
    'heripantomorrow',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223523971136356373/koishi-pat-0002.png',
).with_action(
    ACTION_TAG_PAT, 0, komeiji_koishi_id,
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220480274861785148/mamizou-nue-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, futatsuiwa_mamizou_id, houjuu_nue_id,
).with_creator(
    'verderayo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223311004818079867/marisa-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, kirisame_marisa_id,
).with_creator(
    'mukkushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223530588611284992/orin-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, kaenbyou_rin_id,
).with_creator(
    'renka (sutegoma25)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223309868082135170/orin-satori-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, komeiji_satori_id, kaenbyou_rin_id,
).with_creator(
    'renka (sutegoma25)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220498038850715779/parsee-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, mizuhashi_parsee_id,
).with_creator(
    'bebeneko',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223526207543443486/parsee-yuugi-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, hoshiguma_yuugi_id, mizuhashi_parsee_id,
).with_creator(
    'sanomaki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220489732346085376/reimu-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, hakurei_reimu_id, hakurei_reimu_id,
).with_creator(
    'kirero',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220486953707765770/reimu-yukari-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, yakumo_yukari_id, hakurei_reimu_id,
).with_creator(
    'natsuk',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220492733462876270/rumia-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, rumia_id,
).with_creator(
    'shinekalta',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220479886460977182/suika-yuugi-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, hoshiguma_yuugi_id, ibuki_suika_id,
).with_creator(
    'suna (sunaipu)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220477581795786752/suwako-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, moriya_suwako_id,
).with_creator(
    'kujira-kousen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220479334934904943/youmu-yuyuko-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'rai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155211020483174470/akyuu-kosuzu-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, hieda_no_akyuu_id, motoori_kosuzu_id),
    (ACTION_TAG_POCKY, motoori_kosuzu_id, hieda_no_akyuu_id),
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223995355973156985/alice-marisa-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_POCKY, margatroid_alice_id, kirisame_marisa_id),
).with_creator(
    'manjuu teishoku / 饅頭定食',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223996169852686377/alice-mystia-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, lorelei_mystia_id, margatroid_alice_id),
    (ACTION_TAG_POCKY, margatroid_alice_id, lorelei_mystia_id),
).with_creator(
    'ayagi daifuku',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223993131884609596/aya-hatate-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, himekaidou_hatate_id, shameimaru_aya_id),
    (ACTION_TAG_POCKY, shameimaru_aya_id, himekaidou_hatate_id),
).with_creator(
    'coco (r5m)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155416757964640266/aya-remilia-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_remilia_id, shameimaru_aya_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155417439706824734/chen-orin-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, chen_id, kaenbyou_rin_id),
    (ACTION_TAG_POCKY, kaenbyou_rin_id, chen_id),
).with_creator(
    'fujimiya kikyou / 藤見屋桔梗',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155418080961368074/chen-ran-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, chen_id, yakumo_ran_id,
).with_creator(
    'gustav / ぐすたふ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223997595039567882/chen-ran-pocky-0001.png',
).with_actions(
    (ACTION_TAG_POCKY, yakumo_ran_id, chen_id),
    (ACTION_TAG_POCKY, chen_id, yakumo_ran_id),
).with_creator(
    'japa / じゃぱ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223997595391754260/chen-ran-pocky-0002.png',
).with_action(
    ACTION_TAG_POCKY, chen_id, yakumo_ran_id,
).with_creator(
    'japa / じゃぱ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155418521304563732/chiruno-dai-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, chiruno_id, daiyousei_id),
    (ACTION_TAG_POCKY, daiyousei_id, chiruno_id),
).with_creator(
    'mamemochi / まめもち',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224002839488106577/chiruno-rumia-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, chiruno_id, rumia_id,
).with_creator(
    'torichiyo / とりちよ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1236210240312180816/flandre-koishi-remilia-satori-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_POCKY, scarlet_flandre_id, komeiji_koishi_id),
).with_characters(
    scarlet_remilia_id,
    komeiji_satori_id,
).with_creator(
    'minamura haruki / 皆 村',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223993460541882378/flandre-koishi-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Teeku / てぇく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223993460865110076/flandre-koishi-pocky-0002.png',
).with_action(
    ACTION_TAG_POCKY, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'shan',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155419036797124628/flandre-remilia-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'sakrear',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155419380402892880/flandre-remilia-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'sakrear',
).with_editor(
    'Scarlet Flandre',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224001610129342636/flandre-remilia-pocky-0002.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'fumi11',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224001610565292133/flandre-remilia-pocky-0003.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'kusogappa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155420220245155850/kagerou-remilia-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, imaizumi_kagerou_id, scarlet_remilia_id),
    (ACTION_TAG_POCKY, scarlet_remilia_id, imaizumi_kagerou_id),
).with_creator(
    'ziran de ph shizhi tuan / 自燃的ph试纸团',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224000873089339552/kagerou-wakasagihime-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, wakasagihime_id, imaizumi_kagerou_id,
).with_creator(
    'kaginoni / かぎのに',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224004869220728912/kanako-suwako-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, moriya_suwako_id, yasaka_kanako_id,
).with_creator(
    'keemoringo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155420854105157742/keine-mokou-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, kamishirasawa_keine_id, fujiwara_no_mokou_id),
    (ACTION_TAG_POCKY, fujiwara_no_mokou_id, kamishirasawa_keine_id),
).with_creator(
    'zawameki / ざわめき',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155421417085603850/keine-mokou-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'hijikawa arashi / 肱川 嵐',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223995601637609512/keine-mokou-pocky-0002.png',
).with_action(
    ACTION_TAG_POCKY, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    '6',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224003250492018698/koakuma-sakuya-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, izayoi_sakuya_id, koakuma_id,
).with_creator(
    '3692materia / 浅間清正',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223996582148571277/kogasa-nue-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_POCKY, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'kitano / きたの！',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155423779367944242/koishi-kokoro-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'cato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223992298376007750/koishi-kokoro-pocky-0001.png',
).with_actions(
    (ACTION_TAG_POCKY, komeiji_koishi_id, hata_no_kokoro_id),
    (ACTION_TAG_POCKY, hata_no_kokoro_id, komeiji_koishi_id),
).with_creator(
    'kiryuu soma',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223994561941209089/koishi-kokoro-pocky-0002.png',
).with_actions(
    (ACTION_TAG_POCKY, hata_no_kokoro_id, komeiji_koishi_id),
    (ACTION_TAG_POCKY, komeiji_koishi_id, hata_no_kokoro_id),
).with_creator(
    'Zan / ざん',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155424037099544632/koishi-satori-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'komaku juushoku / 鼓膜住職',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155424507054530600/koishi-satori-pocky-0001.png',
).with_actions(
    (ACTION_TAG_POCKY, komeiji_koishi_id, komeiji_satori_id),
    (ACTION_TAG_POCKY, komeiji_satori_id, komeiji_koishi_id),
).with_creator(
    'gochou / 伍長',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223534649738006641/koishi-satori-pocky-0002.gif',
).with_action(
    ACTION_TAG_POCKY, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'satori suki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294608422272106579/lily_white-rumia-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, lily_white_id, rumia_id),
    (ACTION_TAG_POCKY, rumia_id, lily_white_id),
).with_creator(
    'mitsubasa miu / 魅翼',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1232749283888070788/mamizou-ran-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, yakumo_ran_id, futatsuiwa_mamizou_id,
).with_creator(
    'littlecloudie',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155425812003180584/maribel-renko-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_POCKY, usami_renko_id, hearn_maribel_id),
).with_creator(
    'senba chidori / 千羽チドリ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224002516287492250/maribel-renko-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, usami_renko_id, hearn_maribel_id,
).with_creator(
    'imi_humei / フメイ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224002516686213120/maribel-renko-pocky-0002.png',
).with_action(
    ACTION_TAG_POCKY, usami_renko_id, hearn_maribel_id,
).with_creator(
    'tsukiori sasa / 月居咲々',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155427814682669170/marisa-reimu-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_POCKY, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'uyu-nagi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155428193940013106/marisa-reimu-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'hitte5416 / 辣酱',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155428618940452954/marisa-reimu-pocky-0002.png',
).with_action(
    ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'ookashippo / 大岡尻尾',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155428858112254002/marisa-reimu-pocky-0003.png',
).with_actions(
    (ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_POCKY, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'pasutel',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224001376967983104/marisa-reimu-pocky-0004.png',
).with_actions(
    (ACTION_TAG_POCKY, hakurei_reimu_id, kirisame_marisa_id),
    (ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id),
).with_creator(
    'iwatobi hiro / いわとび ひろ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155429318013493288/meiling-sakuya-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'yuuta / 勇太',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224003529597784165/meiling-sakuya-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'tima',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155430157331472394/minamitsu-nue-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, murasa_minamitsu_id, houjuu_nue_id,
).with_creator(
    'hisona',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223999446355017958/mystia-rumia-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, rumia_id, lorelei_mystia_id,
).with_creator(
    'earlgrey',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223998997077954560/mystia-yuyuko-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, saigyouji_yuyuko_id, lorelei_mystia_id,
).with_creator(
    'nise nanatsura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155431623265894540/nazrin-shou-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, toramaru_shou_id, nazrin_id,
).with_creator(
    'masha',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224004228310368407/nazrin-shou-pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY, nazrin_id, toramaru_shou_id,
).with_creator(
    'bbb',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1155432393444950046/patchouli-remilia-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, patchouli_knowledge_id, scarlet_remilia_id),
    (ACTION_TAG_POCKY, scarlet_remilia_id, patchouli_knowledge_id),
).with_creator(
    'sakaetomoyuu / 栄智ゆう',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224000604205092965/patchouli-youmo-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, patchouli_knowledge_id, konpaku_youmu_id,
).with_creator(
    'nigo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259050670812561439/reimu-suika-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, hakurei_reimu_id, ibuki_suika_id),
    (ACTION_TAG_POCKY, ibuki_suika_id, hakurei_reimu_id),
).with_creator(
    'shinekalta',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224004617533132872/reimu-tenshi-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, hinanawi_tenshi_id, hakurei_reimu_id,
).with_creator(
    'ichiyan',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1223998031574339635/reimu-yukari-youmu-yuyuko-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, saigyouji_yuyuko_id, yakumo_yukari_id),
    (ACTION_TAG_POCKY, yakumo_yukari_id, saigyouji_yuyuko_id),
).with_characters(
    hakurei_reimu_id,
    konpaku_youmu_id,
).with_creator(
    'terimayo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224004000932958319/remilia-satori-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_remilia_id, komeiji_satori_id,
).with_creator(
    'Genbu / げんぶ',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224005371627180032/sanae-suwako-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, moriya_suwako_id, kochiya_sanae_id),
    (ACTION_TAG_POCKY, kochiya_sanae_id, moriya_suwako_id),
).with_creator(
    'cis',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1224000265007665192/sanae-youmu-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, konpaku_youmu_id, kochiya_sanae_id,
).with_creator(
    'Shirota Shinobu / 白田 忍',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1208773143200661554/satori-suika-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, komeiji_satori_id, ibuki_suika_id),
    (ACTION_TAG_POCKY, ibuki_suika_id, komeiji_satori_id),
).with_creator(
    'Scarristo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294657520828158045/aya-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, shameimaru_aya_id, shameimaru_aya_id,
).with_creator(
    'futatsuki eru',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294657775820869632/byakuren-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hijiri_byakuren_id, hijiri_byakuren_id,
).with_creator(
    'cpu (hexivision)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294657856360026113/byakuren-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hijiri_byakuren_id, hijiri_byakuren_id,
).with_creator(
    'han (jackpot)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294657989730631763/chiruno-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, chiruno_id, chiruno_id,
).with_creator(
    'shokuyou pants',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658141946118204/eiki-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, shiki_eiki_yamaxanadu_id, shiki_eiki_yamaxanadu_id,
).with_creator(
    'guard vent jun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658451410255902/flandre-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'mamemochi',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658452496318506/flandre-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'zerocat',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658453159153775/flandre-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'puuakachan',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658453641367573/flandre-pocky_self-0003.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'sasurai no kuchibuefuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658454161588254/flandre-pocky_self-0004.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'takamoto akisa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658454509850634/flandre-pocky_self-0005.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'tosura-ayato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294658454908305438/flandre-pocky_self-0006.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_flandre_id, scarlet_flandre_id,
).with_creator(
    'misa (kaeruhitode)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659030438121623/futo-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, mononobe_no_futo_id, mononobe_no_futo_id,
).with_creator(
    'kuzumomo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659200601034923/hatate-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, himekaidou_hatate_id, himekaidou_hatate_id,
).with_creator(
    'shiranui (wasuresateraito)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659207613648957/hatate-pocky_pocky-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, himekaidou_hatate_id, himekaidou_hatate_id,
).with_creator(
    '*gomi (gomitin)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659412883017880/iku-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, nagae_iku_id, nagae_iku_id,
).with_creator(
    'etosen',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659576020336650/kagerou-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, imaizumi_kagerou_id, imaizumi_kagerou_id,
).with_creator(
    'rokugou daisuke',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659576540565616/kagerou-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, imaizumi_kagerou_id, imaizumi_kagerou_id,
).with_creator(
    'tetsuhige / 鉄髭',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659891746836570/keine-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kamishirasawa_keine_id, kamishirasawa_keine_id,
).with_creator(
    'rebecca (keinelove)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294659998600663051/kogasa-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, tatara_kogasa_id, tatara_kogasa_id,
).with_creator(
    'muginon',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660157766369401/koishi-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, komeiji_koishi_id, komeiji_koishi_id,
).with_creator(
    'oshiaki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660158143594506/koishi-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, komeiji_koishi_id, komeiji_koishi_id,
).with_creator(
    'sukima (crie)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660158554902528/koishi-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, komeiji_koishi_id, komeiji_koishi_id,
).with_creator(
    'ocha (ochappie)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660388297904178/kokoro-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hata_no_kokoro_id, hata_no_kokoro_id,
).with_creator(
    'hammer (sunset beach_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660508745465958/komachi-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, onozuka_komachi_id, onozuka_komachi_id,
).with_creator(
    'harakune (mugennero)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660817723064320/lily_black-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, lily_black_id, lily_black_id,
).with_creator(
    'earlgrey',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660818105008179/lily_white-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, lily_white_id, lily_white_id,
).with_creator(
    'nonotan',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660986447335505/marisa-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kirisame_marisa_id, kirisame_marisa_id,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294660986871091342/marisa-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kirisame_marisa_id, kirisame_marisa_id,
).with_creator(
    'sanpa',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661163086381087/medi-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, medicine_melancholy_id, medicine_melancholy_id,
).with_creator(
    'dqn (dqnww)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661288055537755/miko-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, toyosatomimi_no_miko_id, toyosatomimi_no_miko_id,
).with_creator(
    'makuwauri',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661408901828628/mokou-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, fujiwara_no_mokou_id, fujiwara_no_mokou_id,
).with_creator(
    'hijikawa arashi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661409313001532/mokou-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, fujiwara_no_mokou_id, fujiwara_no_mokou_id,
).with_creator(
    'hiyori-o',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661626657640498/momiji-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, inubashiri_momiji_id, inubashiri_momiji_id,
).with_creator(
    'elu butyo',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661627089522768/momiji-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, inubashiri_momiji_id, inubashiri_momiji_id,
).with_creator(
    'katsumi5o',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661627563475065/momiji-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, inubashiri_momiji_id, inubashiri_momiji_id,
).with_creators(
    'ginzake (mizuumi)', 'shake (sakana)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661887946133504/mystia-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, lorelei_mystia_id, lorelei_mystia_id,
).with_creator(
    'phantom2071',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294661999875199059/nazrin-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, nazrin_id, nazrin_id,
).with_creator(
    'kibayashi kimori',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662169304105065/nue-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, houjuu_nue_id, houjuu_nue_id,
).with_creator(
    'makita (vector1525)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662169706762372/nue-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, houjuu_nue_id, houjuu_nue_id,
).with_creator(
    'igakusei',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662344399523860/okuu-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, reiuji_utsuho_id, reiuji_utsuho_id,
).with_creator(
    'sinzan',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662464507609088/orin-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kaenbyou_rin_id, kaenbyou_rin_id,
).with_creator(
    'kuromari (runia)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662464822186024/orin-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kaenbyou_rin_id, kaenbyou_rin_id,
).with_creators(
    'takasu', 'tks (chikuwa)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662647802757193/patchouli-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, patchouli_knowledge_id, patchouli_knowledge_id,
).with_creator(
    'namiki (remiter00)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662648092426301/patchouli-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, patchouli_knowledge_id, patchouli_knowledge_id,
).with_creator(
    'natsuki (silent selena_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662648465723434/patchouli-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, patchouli_knowledge_id, patchouli_knowledge_id,
).with_creator(
    'porurin (do-desho)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662903747579960/ran-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, yakumo_ran_id, yakumo_ran_id,
).with_creator(
    'dearmybrothers',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294662904187977838/ran-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, yakumo_ran_id, yakumo_ran_id,
).with_creator(
    'dearmybrothers',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663083553456239/reimu-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hakurei_reimu_id, hakurei_reimu_id,
).with_creators(
    'h sakray', 'sakurai haruto',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663083884679260/reimu-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hakurei_reimu_id, hakurei_reimu_id,
).with_creator(
    'aosi (wasabiranzy)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663084194926592/reimu-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hakurei_reimu_id, hakurei_reimu_id,
).with_creator(
    'pasutel',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663420431302728/remilia-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_remilia_id, scarlet_remilia_id,
).with_creator(
    'beni kurage',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663421601644544/remilia-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_remilia_id, scarlet_remilia_id,
).with_creator(
    'yamasuta',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663421966680198/remilia-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, scarlet_remilia_id, scarlet_remilia_id,
).with_creator(
    'misa (kaeruhitode)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663646428921887/rumia-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, rumia_id, rumia_id,
).with_creator(
    'natoubee',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663752574308425/sakuya-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, izayoi_sakuya_id, izayoi_sakuya_id,
).with_creator(
    'caramell0501',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663895167795242/sanae-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kochiya_sanae_id, kochiya_sanae_id,
).with_creator(
    'fueiku',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294663895583162448/sanae-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kochiya_sanae_id, kochiya_sanae_id,
).with_creator(
    'osashin (osada)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664088328208406/satori-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, komeiji_satori_id, komeiji_satori_id,
).with_creator(
    'noumin joemanyodw',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664088802299945/satori-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, komeiji_satori_id, komeiji_satori_id,
).with_creator(
    'toritori (yakitoriya)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664313830772826/suwako-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, moriya_suwako_id, moriya_suwako_id,
).with_creator(
    'gamuo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664433490071573/tenshi-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, hinanawi_tenshi_id, hinanawi_tenshi_id,
).with_creator(
    'ruu (tksymkw)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664580118872146/wriggle-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, wriggle_nightbug_id, wriggle_nightbug_id,
).with_creator(
    'kajiyama',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664580487843892/wriggle-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, wriggle_nightbug_id, wriggle_nightbug_id,
).with_creator(
    'cato (monocatienus)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664863691313182/youmu-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'shironeko yuuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664864731496448/youmu-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'kame (kamepan44231)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664865264435251/youmu-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'moni monico',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664865570361385/youmu-pocky_self-0003.png',
).with_action(
    ACTION_TAG_POCKY_SELF, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'katanakko daisuki',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294664865901969509/youmu-pocky_self-0004.png',
).with_action(
    ACTION_TAG_POCKY_SELF, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'enelis',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294665161990475786/yukari-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, yakumo_yukari_id, yakumo_yukari_id,
).with_creator(
    'yoshihiro-m',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294665298812600330/yuuka-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kazami_yuuka_id, kazami_yuuka_id,
).with_creator(
    'kanta (pixiv9296614)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294665299236356219/yuuka-pocky_self-0001.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kazami_yuuka_id, kazami_yuuka_id,
).with_creator(
    'mokku',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294665299571769434/yuuka-pocky_self-0002.png',
).with_action(
    ACTION_TAG_POCKY_SELF, kazami_yuuka_id, kazami_yuuka_id,
).with_creator(
    'roki (hirokix)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294665546159099945/yuyuko-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, saigyouji_yuyuko_id, saigyouji_yuyuko_id,
).with_creator(
    'shiranui (wasuresateraito)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220263200050774076/flandre-remilia-tickle-0000.png',
).with_action(
    ACTION_TAG_TICKLE, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'yukiririn',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1220263410630004756/koishi-orin-satori-tickle-0000.png',
).with_action(
    ACTION_TAG_TICKLE, komeiji_satori_id, komeiji_koishi_id,
).with_character(
    kaenbyou_rin_id,
).with_creator(
    '13-gou',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308909254760988773/doremy-sagume-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, doremy_sweet_id, kishin_sagume_id,
).with_creator(
    'muyue',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308912673588514917/reisen-tewi-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'shirosato',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308908922207473694/kanako-suwako-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, moriya_suwako_id, yasaka_kanako_id,
).with_creator(
    'ame iru',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308907988391690330/marisa-nazrin-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, nazrin_id, kirisame_marisa_id,
).with_creator(
    'sznkrs',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308910047421530223/kaguya-mokou-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, fujiwara_no_mokou_id, houraisan_kaguya_id,
).with_creator(
    'jiege',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308911077957828608/keine-mokou-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'eichi yuu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308908539950927943/koishi-satori-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'tsugetsuge',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308909899631165531/keiki-mayumi-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, joutouguu_mayumi_id, haniyasushin_keiki_id,
).with_creator(
    'yamase',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308907461356421150/futo-miko-tojiko-lap_sleep-0000.png',
).with_actions(
    (ACTION_TAG_LAP_SLEEP, mononobe_no_futo_id, soga_no_tojiko_id),
    (ACTION_TAG_LAP_SLEEP, toyosatomimi_no_miko_id, soga_no_tojiko_id),
).with_creator(
    'ashiyu (ashu ashu_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308909757817552997/marisa-reimu-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'muzuki uruu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308908137599995946/maribel-renko-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hearn_maribel_id, usami_renko_id,
).with_creator(
    'fuukadia (narcolepsy)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308907790735118337/chen-ran-yukari-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'chanta (ayatakaoisii)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308912450652995634/chen-ran-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, chen_id, yakumo_ran_id,
).with_creator(
    'namuko',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308908740807757885/kanako-suwako-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, moriya_suwako_id, yasaka_kanako_id,
).with_creator(
    'wataichi meko',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308910941106081873/mamizou-nue-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, houjuu_nue_id, futatsuiwa_mamizou_id,
).with_creator(
    'daniwae',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308907044409180180/flandre-remilia-sakuya-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, scarlet_remilia_id, scarlet_flandre_id,
).with_character(
    izayoi_sakuya_id,
).with_creator(
    'satou kibi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308909441260851304/shion-tenshi-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, yorigami_shion_id, hinanawi_tenshi_id,
).with_creator(
    'piyodesu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239496658413289492/kanako-suwako-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, moriya_suwako_id, yasaka_kanako_id,
).with_creator(
    'ame iru',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239496658958680074/patchouli-remilia-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, patchouli_knowledge_id, scarlet_remilia_id,
).with_creator(
    'eichi yuu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677109775663204/yuyuko-like-0004.png',
).with_action(
    ACTION_TAG_LIKE, 0, saigyouji_yuyuko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677228377997322/flandre-okina-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, scarlet_flandre_id, matara_okina_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239500064355913728/aya-megumu-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, iizunamaru_megumu_id, shameimaru_aya_id,
).with_creator(
    'raptor7',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239500712560431126/chiruno-sunny-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, sunny_milk_id, chiruno_id,
).with_creator(
    'senmura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239501762780463114/koishi-satori-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'meno~n',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239502950016225310/aya-reimu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, hakurei_reimu_id,
).with_creator(
    'sakic43899',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239504389324935188/aya-reimu-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, hakurei_reimu_id,
).with_creator(
    'sakic43899',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239504387974369352/aya-reimu-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, shameimaru_aya_id, hakurei_reimu_id,
).with_creator(
    'sakic43899',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1239504388595122247/aya-reimu-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, shameimaru_aya_id, hakurei_reimu_id,
).with_creator(
    'sakic43899',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242232103517552732/marisa-reimu-kiss-0002.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'aihara-rina',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242364420462612490/sagume-seiran-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, kishin_sagume_id, seiran_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242365774048530483/kagerou-tewi-hug-nom-0000.png',
).with_actions(
    (ACTION_TAG_HUG, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_NOM, imaizumi_kagerou_id, inaba_tewi_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242367008327335936/alice-aya-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, margatroid_alice_id,
).with_creator(
    'indis',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242368092059865161/aya-chiruno-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, chiruno_id,
).with_creator(
    'kototoki',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294208753482334220/aya-chiruno-kiss-0000.gif',
).with_action(
    ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id,
).with_creator(
    'kototoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242370408011792445/aya-chiruno-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, chiruno_id,
).with_creator(
    'kototoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242370957926989834/alice-marisa-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, margatroid_alice_id, kirisame_marisa_id,
).with_creator(
    'kototoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275115959023177798/seiga-yoshika-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508058042250559488/kagerou-tewi-bully-nom-0000.png',
).with_actions(
    (ACTION_TAG_BULLY, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_NOM, imaizumi_kagerou_id, inaba_tewi_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508050831034028092/kagerou-tewi-handhold-happy-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_HANDHOLD, inaba_tewi_id, imaizumi_kagerou_id),
    (ACTION_TAG_HAPPY, imaizumi_kagerou_id, inaba_tewi_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242374790698893343/kagerou-tewi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, imaizumi_kagerou_id, inaba_tewi_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242375506507075674/kagerou-tewi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, inaba_tewi_id, imaizumi_kagerou_id,
).with_creator(
    'Haruwaka 064',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242376905865560074/kagerou-tewi-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, imaizumi_kagerou_id, inaba_tewi_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1242378636926128148/aya-wriggle-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, shameimaru_aya_id, wriggle_nightbug_id,
).with_creator(
    'madara inosuke',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244249925416648857/koishi-kokoro-hug-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HUG, hata_no_kokoro_id, komeiji_koishi_id),
    (ACTION_TAG_KISS, hata_no_kokoro_id, komeiji_koishi_id),
).with_creator(
    'mino (minori)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244251589309501460/ran-yukari-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, yakumo_yukari_id, yakumo_ran_id,
).with_creator(
    'kirisita',
).with_editor(
    'HuyaneMatsu',
)


TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244252640007819285/mamizou-ran-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, futatsuiwa_mamizou_id, yakumo_ran_id),
    (ACTION_TAG_KISS, yakumo_ran_id, futatsuiwa_mamizou_id),
).with_creator(
    'littlecloudie',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244253103910551674/flandre-koishi-kiss-0006.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'kirby (tiokirby)'
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244253586226155580/kogasa-sekibanki-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, tatara_kogasa_id, sekibanki_id),
    (ACTION_TAG_KISS, sekibanki_id, tatara_kogasa_id),
).with_creator(
    'puchimirin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244254703647330415/kanako-suwako-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, moriya_suwako_id, yasaka_kanako_id,
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244255837971550321/hecatia-junko-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, junko_id, lapislazuli_hecatia_id,
).with_creator(
    'neold',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244257374101831732/saki-yachie-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, kurokoma_saki_id, kicchou_yachie_id),
    (ACTION_TAG_KISS, kicchou_yachie_id, kurokoma_saki_id),
).with_creator(
    'inuko (ink0425)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244257875392598066/meiling-sakuya-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, hong_meiling_id, izayoi_sakuya_id),
    (ACTION_TAG_KISS, izayoi_sakuya_id, hong_meiling_id),
).with_creator(
    'soubi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307793524166720/reimu-sanae-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, kochiya_sanae_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307794501308446/reimu-sanae-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307794992300152/alice-marisa-hug-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_KISS, kirisame_marisa_id, margatroid_alice_id),
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307795273322576/alice-marisa-kiss-0003.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307795621314673/alice-marisa-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307795902464081/alice-marisa-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, margatroid_alice_id, kirisame_marisa_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307796342608004/alice-marisa-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307796703314120/alice-marisa-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, margatroid_alice_id, kirisame_marisa_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307797093388400/alice-marisa-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307797877719081/reimu-sanae-hug-0001.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HUG, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307815401787473/alice-marisa-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244307815837728849/alice-marisa-kiss-0004.png',
).with_actions(
    (ACTION_TAG_KISS, margatroid_alice_id, kirisame_marisa_id),
    (ACTION_TAG_KISS, kirisame_marisa_id, margatroid_alice_id),
).with_creator(
    'tsuno no hito',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308910192687190026/akyuu-kosuzu-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, motoori_kosuzu_id, hieda_no_akyuu_id,
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329882314473572/koishi-kokoro-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308909097466200105/hecatia-junko-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, junko_id, lapislazuli_hecatia_id,
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329883631358052/eiki-komachi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, onozuka_komachi_id, shiki_eiki_yamaxanadu_id,
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329884487254027/maribel-renko-hug-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
    (ACTION_TAG_KISS, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_KISS, usami_renko_id, hearn_maribel_id),
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329885133045873/alice-sakuya-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, izayoi_sakuya_id, margatroid_alice_id,
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329885518794822/kogasa-raiko-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, tatara_kogasa_id, horikawa_raiko_id),
    (ACTION_TAG_HUG, horikawa_raiko_id, tatara_kogasa_id),
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329885938483321/marisa-reimu-kiss-0003.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329886248730654/hecatia-junko-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, lapislazuli_hecatia_id, junko_id),
    (ACTION_TAG_KISS, junko_id, lapislazuli_hecatia_id),
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244329886706040933/marisa-reimu-hug-0004.png',
).with_actions(
    (ACTION_TAG_HUG, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'nekolina',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308906720730419282/koishi-okuu-orin-satori-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, komeiji_koishi_id, komeiji_satori_id,
).with_characters(
    kaenbyou_rin_id,
    reiuji_utsuho_id,
).with_creator(
    'eru aise',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362795391385691/reimu-sanae-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'mokutan (link machine_id)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362805663105167/reimu-sanae-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362806917074983/reimu-sanae-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kochiya_sanae_id,
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362807969972244/reimu-sanae-kiss-0003.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kochiya_sanae_id,
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362809006096535/reimu-sanae-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HANDHOLD, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362810197282846/reimu-sanae-kiss-0004.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kochiya_sanae_id,
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362810738086018/reimu-sanae-hug-0005.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HUG, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362811505905674/reimu-sanae-hug-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HUG, kochiya_sanae_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_KISS, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362812692889661/reimu-sanae-hug-0004.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HUG, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362813753790556/reimu-sanae-hug-0003.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HUG, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244362814580330636/reimu-sanae-kiss-0005.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kochiya_sanae_id,
).with_creator(
    'mokutan (link machine_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244549231646216223/hecatia-junko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, lapislazuli_hecatia_id, junko_id,
).with_creator(
    'frogsnake',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244552423729528853/aya-hatate-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, shameimaru_aya_id, himekaidou_hatate_id),
    (ACTION_TAG_KISS, himekaidou_hatate_id, shameimaru_aya_id),
).with_creator(
    'springarashi02',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244552424673251368/flandre-koishi-marisa-handhold-hug-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HUG, scarlet_flandre_id, kirisame_marisa_id),
    (ACTION_TAG_HUG, komeiji_koishi_id, kirisame_marisa_id),
).with_creator(
    'springarashi02',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244552425575026728/marisa-reimu-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'springarashi02',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244552426434990120/megumu-tsukasa-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, iizunamaru_megumu_id, kudamaki_tsukasa_id),
    (ACTION_TAG_HANDHOLD, kudamaki_tsukasa_id, iizunamaru_megumu_id),
).with_creator(
    'springarashi02',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244552426988638299/hecatia-junko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, lapislazuli_hecatia_id, junko_id,
).with_creator(
    'springarashi02',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244655431075237938/okuu-orin-hug-0009.png',
).with_action(
    ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id,
).with_creator(
    'mizuga',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244655431410778203/luna-star-sunny-poke-0000.png',
).with_actions(
    (ACTION_TAG_POKE, sunny_milk_id, luna_child_id),
    (ACTION_TAG_POKE, star_sapphire_id, luna_child_id),
).with_creator(
    'mizuga',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244655431985401906/momiji-ran-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_ran_id, inubashiri_momiji_id,
).with_creator(
    'mizuga',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244655432585445498/koishi-ran-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, yakumo_ran_id,
).with_creator(
    'mizuga',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244655432925052928/hatate-momiji-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_ran_id, inubashiri_momiji_id,
).with_creator(
    'mizuga',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244655433344618556/okuu-orin-hug-0008.png',
).with_actions(
    (ACTION_TAG_HUG, reiuji_utsuho_id, kaenbyou_rin_id),
    (ACTION_TAG_HUG, kaenbyou_rin_id, reiuji_utsuho_id),
).with_creator(
    'mizuga',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244680704705433701/orin-dance-0000.gif',
).with_action(
    ACTION_TAG_DANCE, kaenbyou_rin_id, 0,
).with_creator(
    'azurereindeer',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244680705280184452/seiga-yoshika-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'azurereindeer',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244682028130111599/reisen-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, inaba_udongein_reisen_id,
).with_creator(
    'diving penguin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244682028130111599/reisen-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, inaba_udongein_reisen_id,
).with_creator(
    'diving penguin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244682935966367825/youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'nyarocks',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244686205132476577/wriggle-yamame-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kurodani_yamame_id, wriggle_nightbug_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244686205669478461/koishi-satori-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, komeiji_satori_id),
    (ACTION_TAG_HANDHOLD, komeiji_satori_id, komeiji_koishi_id),
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244686206164533338/alice-marisa-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, margatroid_alice_id, kirisame_marisa_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244686206516858992/nazrin-orin-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kaenbyou_rin_id, nazrin_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244691802963841125/flandre-remilia-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, scarlet_remilia_id),
    (ACTION_TAG_HANDHOLD, scarlet_remilia_id, scarlet_flandre_id),
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244686207485739130/reimu-sanae-tickle-0000.png',
).with_action(
    ACTION_TAG_TICKLE, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308911875282571294/hina-nitori-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, kawashiro_nitori_id, kagiyama_hina_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244686208341250068/futo-ichirin-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, kumoi_ichirin_id, mononobe_no_futo_id,
).with_creator(
    'bwell',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244695039423156244/junko-reisen-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, junko_id, inaba_udongein_reisen_id,
).with_creator(
    'guming diban',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244697424795013191/marisa-reimu-kiss-0004.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'amaama',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244697425097130064/marisa-reimu-hug-0005.png',
).with_actions(
    (ACTION_TAG_HUG, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'amaama',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244697425478815875/chen-ran-yukari-hug-0001.png',
).with_actions(
    (ACTION_TAG_HUG, chen_id, yakumo_ran_id),
    (ACTION_TAG_HUG, yakumo_yukari_id, yakumo_ran_id),
).with_creator(
    'amaama',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308909567966445608/marisa-reimu-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'amaama',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259050462682939422/flandre-remilia-pocky-0004.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721477106925638/kogasa-nue-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, tatara_kogasa_id, houjuu_nue_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721477383618691/chiruno-wakasagihime-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, chiruno_id, wakasagihime_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721477618765928/kagerou-sekibanki-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, sekibanki_id, imaizumi_kagerou_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721477937401981/kagerou-yatsuhashi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, imaizumi_kagerou_id, tsukumo_yatsuhashi_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721478218285137/benben-yatsuhashi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, tsukumo_yatsuhashi_id, tsukumo_benben_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721478461820959/benben-seija-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, tsukumo_benben_id, kijin_seija_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721478713217087/chiruno-raiko-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, horikawa_raiko_id, chiruno_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244721479082578085/clownpiece-junko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, junko_id, clownpiece_id,
).with_creator(
    'misha (hoongju)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244731603305893939/kagerou-tewi-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, imaizumi_kagerou_id, inaba_tewi_id,
).with_creator(
    'Haruwaka 064',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244737754735055008/kogasa-sanae-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, kochiya_sanae_id, tatara_kogasa_id,
).with_creator(
    'piyodesu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244738527997067485/kogasa-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, tatara_kogasa_id,
).with_creator(
    'piyodesu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1270701692425601086/aya-momiji-pat-0002.gif',
).with_action(
    ACTION_TAG_PAT, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'shimouki izui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244742544101736498/hina-momiji-pat-0000.gif',
).with_action(
    ACTION_TAG_PAT, kagiyama_hina_id, inubashiri_momiji_id,
).with_creator(
    '1641 (chfhrtor94)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244743345637560400/meiling-sakuya-pat-0000.gif',
).with_action(
    ACTION_TAG_PAT, izayoi_sakuya_id, hong_meiling_id,
).with_creator(
    'ayano (ayn398)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244744486035390545/koishi-satori-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'yimudesu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1244744486794428477/alice-yuuka-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, margatroid_alice_id, kazami_yuuka_id),
    (ACTION_TAG_KISS, kazami_yuuka_id, margatroid_alice_id),
).with_creator(
    'yimudesu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259041701247451167/koishi-satori-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'don9899',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259042767678603315/flandre-yuuma-feed-0001.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, toutetsu_yuuma_id,
).with_creator(
    'isu (is88)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259049989812916336/reimu-wakasagihime-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, hakurei_reimu_id, wakasagihime_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047622300143696/chiruno-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, chiruno_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047622845534258/chiruno-reimu-pat-0000.gif',
).with_action(
    ACTION_TAG_PAT, hakurei_reimu_id, chiruno_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047623780732948/flandre-marisa-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, kirisame_marisa_id, scarlet_flandre_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047624456278037/chiruno-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, chiruno_id, 0,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047624841891850/chiruno-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, chiruno_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047638289092648/chiruno-dai-pat-0000.gif',
).with_action(
    ACTION_TAG_PAT, chiruno_id, daiyousei_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047638850998302/chiruno-wave-0000.gif',
).with_action(
    ACTION_TAG_WAVE, chiruno_id, 0,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259047639219965992/shinmyoumaru-bully-0000.gif',
).with_action(
    ACTION_TAG_BULLY, 0, sukuna_shinmyoumaru_id,
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1270672046636007435/chiruno-dai-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, chiruno_id, daiyousei_id),
    (ACTION_TAG_HUG, daiyousei_id, chiruno_id),
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1270672047013625916/chiruno-dai-hug-0001.png',
).with_actions(
    (ACTION_TAG_HUG, chiruno_id, daiyousei_id),
    (ACTION_TAG_HUG, daiyousei_id, chiruno_id),
).with_creator(
    'ferdy\'s lab',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259051075760291850/reimu-wakasagihime-feed-0001.png',
).with_action(
    ACTION_TAG_FEED, hakurei_reimu_id, wakasagihime_id,
).with_creator(
    'tierra misu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259051900649869353/marisa-remilia-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, scarlet_remilia_id, kirisame_marisa_id,
).with_creator(
    'a-xii',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259051901127757924/flandre-yuuma-feed-0002.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, toutetsu_yuuma_id,
).with_creator(
    'a-xii',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259488756726108160/flandre-remilia-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'suwa yasai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259488757338345492/flandre-koishi-hug-0001.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HUG, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'suwa yasai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259488757850177576/remilia-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, 0, scarlet_remilia_id,
).with_creator(
    'suwa yasai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308908392185724948/koishi-satori-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'suwa yasai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259488758743564378/koishi-satori-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'suwa yasai',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502483030409216/flandre-remilia-pocky-0005.png',
).with_action(
    ACTION_TAG_POCKY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502483420745808/meiling-sakuya-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502483919601746/koishi-kokoro-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502484435767358/flandre-remilia-youmu-pat-0000.png',
).with_actions(
    (ACTION_TAG_PAT, konpaku_youmu_id, scarlet_flandre_id),
    (ACTION_TAG_PAT, konpaku_youmu_id, scarlet_remilia_id),
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502485245001820/flandre-koishi-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502485748453417/youmu-yuyuko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, saigyouji_yuyuko_id,
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259502952037486702/flandre-koishi-kiss-0007.png',
).with_actions(
    (ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'sorani (kaeru0768)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259504836764766248/flandre-koishi-kiss-0008.png',
).with_action(
    ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'miy 001',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259504837184327720/flandre-koishi-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'miy 001',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259505939220922490/flandre-koishi-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'mike (mikeneko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259505938218614905/flandre-koishi-kiss-0009.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'mike (mikeneko)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259522534643208224/koishi-satori-kiss-0004.png',
).with_action(
    ACTION_TAG_KISS, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'senzaicha kasukadoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259522535087673505/orin-satori-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, kaenbyou_rin_id, komeiji_satori_id,
).with_creator(
    'senzaicha kasukadoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259522535444316201/koishi-satori-kiss-0003.png',
).with_actions(
    (ACTION_TAG_KISS, komeiji_koishi_id, komeiji_satori_id),
    (ACTION_TAG_KISS, komeiji_satori_id, komeiji_koishi_id),
).with_creator(
    'senzaicha kasukadoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259522535897432219/koishi-satori-hug-0007.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'senzaicha kasukadoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259522536534970408/flandre-remilia-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'senzaicha kasukadoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259523003046432789/chen-orin-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chen_id, kaenbyou_rin_id),
    (ACTION_TAG_HANDHOLD, kaenbyou_rin_id, chen_id),
).with_creator(
    'senzaicha kasukadoki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259524953942790184/koishi-satori-hug-0008.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'de17a',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259524954635108472/remilia-satori-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, komeiji_satori_id,
).with_creator(
    'de17a',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259524955058737223/orin-satori-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, komeiji_satori_id, kaenbyou_rin_id,
).with_creator(
    'de17a',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259526415162802288/reimu-seija-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, hakurei_reimu_id, kijin_seija_id),
    (ACTION_TAG_KISS, kijin_seija_id, hakurei_reimu_id),
).with_creator(
    'natsu (tohotiara)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509102538786471967/koishi-kokoro-dance_with-0000.png',
).with_actions(
    (ACTION_TAG_DANCE_WITH, hata_no_kokoro_id, komeiji_koishi_id),
    (ACTION_TAG_DANCE_WITH, komeiji_koishi_id, hata_no_kokoro_id),
).with_creator(
    'kumamoto (bbtonhk2)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259527700452741182/clownpiece-junko-hug-0001.png',
).with_actions(
    (ACTION_TAG_HUG, clownpiece_id, junko_id),
    (ACTION_TAG_HUG, junko_id, clownpiece_id),
).with_creator(
    'kumamoto (bbtonhk2)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259528648671756298/koishi-kokoro-pocky-0003.png',
).with_actions(
    (ACTION_TAG_POCKY, clownpiece_id, junko_id),
    (ACTION_TAG_POCKY, junko_id, clownpiece_id),
).with_creator(
    'kiryuu soma',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259528664245076030/koishi-kokoro-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'kiryuu soma',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259542026555363489/marisa-reimu-pocky-0005.png',
).with_actions(
    (ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_POCKY, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'yomogi 9392',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259542026995892414/marisa-reimu-kiss-0005.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'yomogi 9392',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259542028040273950/flandre-marisa-reimu-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, kirisame_marisa_id),
    (ACTION_TAG_HUG, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_HUG, kirisame_marisa_id, scarlet_flandre_id),
    (ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'yomogi 9392',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259542028698648607/marisa-reimu-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'yomogi 9392',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259542029260816394/marisa-reimu-kiss-0006.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'yomogi 9392',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1259542330143281255/enoko-marisa-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, mitsugashira_enoko_id, kirisame_marisa_id,
).with_creator(
    'yomogi 9392',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262016689592074300/marisa-reimu-kiss-0008.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'Mito / みと❁',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262016690393317447/marisa-reimu-kiss-0007.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'Mito / みと❁',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262016691802603552/meiling-sakuya-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'Mito / みと❁',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262016694302412930/marisa-reimu-pocky-0007.png',
).with_action(
    ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'Mito / みと❁',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262016695195668581/marisa-reimu-pocky-0006.png',
).with_actions(
    (ACTION_TAG_POCKY, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_POCKY, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'Mito / みと❁',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262016696206622801/flandre-reimu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, hakurei_reimu_id,
).with_creator(
    'Mito / みと❁',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262019335929729145/hijiri-ichirin-koishi-kyouko-mamizou-murasa-nue-shou-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, murasa_minamitsu_id, houjuu_nue_id),
    (ACTION_TAG_KISS, houjuu_nue_id, murasa_minamitsu_id),
).with_characters(
    hijiri_byakuren_id,
    kasodani_kyouko_id,
    futatsuiwa_mamizou_id,
    toramaru_shou_id,
    komeiji_koishi_id,
).with_creator(
    'k0269323474256',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262019336420458556/murasa-nue-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, murasa_minamitsu_id, houjuu_nue_id,
).with_creator(
    'k0269323474256',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262019336902676510/murasa-nue-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, houjuu_nue_id, murasa_minamitsu_id,
).with_creator(
    'k0269323474256',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262019337280290856/murasa-nue-handhold-0000.gif',
).with_actions(
    (ACTION_TAG_HANDHOLD, murasa_minamitsu_id, houjuu_nue_id),
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, murasa_minamitsu_id),
).with_creator(
    'k0269323474256',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262021560642834513/ran-yuuma-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_ran_id, toutetsu_yuuma_id,
).with_creator(
    'chima_q',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262025388453007471/alice-patchouli-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, margatroid_alice_id, patchouli_knowledge_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262025388813582468/flandre-sakuya-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, izayoi_sakuya_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262025389182550036/minoriko-shizuha-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, aki_minoriko_id, aki_shizuha_id),
    (ACTION_TAG_HANDHOLD, aki_shizuha_id, aki_minoriko_id),
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294665727994892328/alice-pocky_self-0000.png',
).with_action(
    ACTION_TAG_POCKY_SELF, margatroid_alice_id, margatroid_alice_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262025390138982481/alice-patchouli-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, margatroid_alice_id, patchouli_knowledge_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262025390617002024/flandre-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, scarlet_flandre_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262025391313256493/alice-patchouli-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, margatroid_alice_id, patchouli_knowledge_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262026532097097728/minoriko-shizuha-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, aki_minoriko_id, aki_shizuha_id,
).with_creator(
    'arnest',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262028750980251718/tewi-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, inaba_tewi_id,
).with_creator(
    'maromi gou',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262029613383684157/remilia-satori-hug-0002.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_remilia_id, komeiji_satori_id),
    (ACTION_TAG_HUG, komeiji_satori_id, scarlet_remilia_id),
).with_creator(
    'sorani (kaeru0768)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262030222757462077/youmu-yuyuko-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'ehehe52921343',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262031422932254832/marisa-youmu-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, konpaku_youmu_id, kirisame_marisa_id,
).with_creator(
    'leon0705',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262031423288643584/marisa-reimu-kiss-0010.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'leon0705',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262031423704006757/marisa-reimu-kiss-0009.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'leon0705',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677406703157309/yuuka-like-0002.png',
).with_action(
    ACTION_TAG_LIKE, 0, kazami_yuuka_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677640539541564/junko-like-0004.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677920018727003/kanako-like-0000.png',
).with_action(
    ACTION_TAG_LIKE, 0, yasaka_kanako_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677641294643312/junko-like-0005.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677642099818526/junko-like-0006.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294677642997403700/junko-like-0007.png',
).with_action(
    ACTION_TAG_LIKE, 0, junko_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294678056790659072/okina-like-0001.png',
).with_action(
    ACTION_TAG_LIKE, 0, matara_okina_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046917513449564/hisami-zanmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yomotsu_hisami_id, nippaku_zanmu_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046913566347294/maribel-renko-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, usami_renko_id, hearn_maribel_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046913943961632/maribel-renko-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_KISS, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046914493419540/maribel-renko-hug-0004.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046914938142750/maribel-renko-hug-0003.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046915327955096/maribel-renko-hug-0002.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046915831529612/maribel-renko-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262046916557017249/maribel-renko-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048693566308359/maribel-renko-hug-0007.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048693817839698/maribel-renko-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048694082076723/maribel-renko-hug-0005.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048694325219338/maribel-renko-kiss-0003.png',
).with_action(
    ACTION_TAG_KISS, usami_renko_id, hearn_maribel_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048694610563195/maribel-renko-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HANDHOLD, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048692299628614/joon-shion-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, yorigami_shion_id, yorigami_joon_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048692609876088/joon-shion-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, yorigami_shion_id, yorigami_joon_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048692966523004/joon-shion-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, yorigami_shion_id, yorigami_joon_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262048693297741955/joon-shion-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yorigami_shion_id, yorigami_joon_id,
).with_creator(
    'Kureko / くれく',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262050606454145167/ran-yuuma-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, toutetsu_yuuma_id, yakumo_ran_id,
).with_creator(
    'polpol',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262051233653461002/flandre-yuuma-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, toutetsu_yuuma_id, scarlet_flandre_id,
).with_creator(
    'Pura / ぷら',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054241355169852/aya-chiruno-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, chiruno_id, shameimaru_aya_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054241678262404/aya-chiruno-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, chiruno_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054242450014228/parsee-yuugi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, mizuhashi_parsee_id, hoshiguma_yuugi_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054243024769064/koishi-kokoro-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, hata_no_kokoro_id),
    (ACTION_TAG_HANDHOLD, hata_no_kokoro_id, komeiji_koishi_id),
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054243712368761/aya-chiruno-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, shameimaru_aya_id, chiruno_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054244366811227/ichirin-murasa-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, kumoi_ichirin_id, murasa_minamitsu_id),
    (ACTION_TAG_KISS, murasa_minamitsu_id, kumoi_ichirin_id),
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308907268267577408/minoriko-shizuha-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, aki_minoriko_id, aki_shizuha_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1262054245436358738/aya-chiruno-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, chiruno_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308912045277708308/aya-chiruno-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, chiruno_id, shameimaru_aya_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275117449578020937/ran-kon-0035.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'sarasadou dan / 更紗灯弾',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275117450266017983/ran-kon-0036.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'sarasadou dan / 更紗灯弾',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275122578926731347/hijiri-miko-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, hijiri_byakuren_id, toyosatomimi_no_miko_id,
).with_creator(
    'makuwauri',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275128043916234917/hijiri-miko-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, hijiri_byakuren_id, toyosatomimi_no_miko_id),
    (ACTION_TAG_KISS, toyosatomimi_no_miko_id, hijiri_byakuren_id),
).with_creator(
    'makuwauri',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275122577941069834/hecatia-junko-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, lapislazuli_hecatia_id, junko_id),
    (ACTION_TAG_HANDHOLD, junko_id, lapislazuli_hecatia_id),
).with_creator(
    'makuwauri',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275122578624876554/seiga-yoshika-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'makuwauri',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275123478315532439/flandre-yuuma-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, toutetsu_yuuma_id, scarlet_flandre_id,
).with_creator(
    'chokomaron',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275124090197381250/aya-momiji-lick-0001.png',
).with_action(
    ACTION_TAG_LICK, inubashiri_momiji_id, shameimaru_aya_id,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129460768768120/ran-kon-0039.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129461381267558/ran-kon-0038.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129463683940412/ran-kon-0037.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129462140440738/marisa-reimu-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129462673113139/maribel-renko-tickle-0000.png',
).with_action(
    ACTION_TAG_TICKLE, usami_renko_id, hearn_maribel_id,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129463193210960/maribel-renko-hug-0010.png',
).with_action(
    ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id,
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275129464069685300/maribel-renko-hug-0009.png',
).with_actions(
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
).with_creator(
    'e.o.',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275132839733493810/aunn-marisa-reimu-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_character(
    komano_aunn_id,
).with_creator(
    'Rina / 里奈',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275132843256975460/marisa-reimu-kiss-0011.png',
).with_actions(
    (ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id),
    (ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id),
).with_creator(
    'Rina / 里奈',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275132841243705375/marisa-reimu-kiss-0013.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'Rina / 里奈',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1275132842174578729/marisa-reimu-kiss-0012.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'Rina / 里奈',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231739002064948/reimu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284239141520936991/reimu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284242869711798343/reimu-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231742080679977/orin-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231741556396164/chiruno-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, chiruno_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284237039499477125/yuuka-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284239142187962458/youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284240065312063509/sakuya-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284242870508978216/koakuma-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, koakuma_id, 0,
).with_creator(
    'mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284242871200907377/reisen-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231742722412738/youmu-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, konpaku_youmu_id, 0,
).with_creator(
    'mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284234047320756244/medi-yuuka-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, kazami_yuuka_id, medicine_melancholy_id,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284235694662881330/wriggle-yuuka-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kazami_yuuka_id, wriggle_nightbug_id),
    (ACTION_TAG_HUG, wriggle_nightbug_id, kazami_yuuka_id),
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231799232532593/remilia-sakuya-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, izayoi_sakuya_id, scarlet_remilia_id,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231795897929800/meiling-sakuya-hug-0007.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231796825002025/meiling-sakuya-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231797139570830/meiling-sakuya-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284231798049603675/meiling-sakuya-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, izayoi_sakuya_id, hong_meiling_id,
).with_creator(
    'mata (matasoup)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284249095657226351/megumu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, iizunamaru_megumu_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284249096214937701/tenshi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hinanawi_tenshi_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284249096919715891/momiji-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, inubashiri_momiji_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284249097624092704/flandre-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284249098278670356/alice-patchouli-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, patchouli_knowledge_id, 0),
    (ACTION_TAG_STARE, margatroid_alice_id, 0),
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284249097624092704/flandre-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284251464419508344/momiji-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, inubashiri_momiji_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284252688451764317/marisa-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'harapan-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412294666780794/marisa-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412293559488593/nue-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412292850782248/junko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412298839986206/flandre-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412297955246150/flandre-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412297225441290/flandre-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412295853637754/flandre-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284412291890020372/flandre-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'nubezon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284415752606322759/reimu-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'hia (xonn)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284415754241970216/kogasa-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'hia (xonn)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284415753487122433/kogasa-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'hia (xonn)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284415754900471839/kogasa-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'hia (xonn)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423825500672000/sakuya-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423826045927425/nazrin-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, nazrin_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423826683330611/orin-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423827249565716/hecatia-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423827794821140/yatsuhashi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, tsukumo_yatsuhashi_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423828981940267/koishi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423842919612476/koishi-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423842583941232/koishi-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423830768451595/kokoro-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hata_no_kokoro_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423829963276288/hina-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423829380136961/tsukasa-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kudamaki_tsukasa_id, 0,
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423828398669885/chen-orin-hug-pat-0000.png',
).with_actions(
    (ACTION_TAG_HUG, chen_id, kaenbyou_rin_id),
    (ACTION_TAG_PAT, kaenbyou_rin_id, chen_id),
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423843317944423/chiruno-flandre-cosplay-stare-0000.png',
).with_actions(
    (ACTION_TAG_COSPLAY, chiruno_id, scarlet_flandre_id),
    (ACTION_TAG_STARE, chiruno_id, 0),
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284423843863334963/chiruno-flandre-cosplay-stare-0001.png',
).with_actions(
    (ACTION_TAG_COSPLAY, scarlet_flandre_id, chiruno_id),
    (ACTION_TAG_STARE, scarlet_flandre_id, 0),
).with_creator(
    'himuhino',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284427744016470057/orin-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'fuuzasa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284427743462817793/orin-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'fuuzasa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469077372309504/keine-mokou-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kamishirasawa_keine_id, fujiwara_no_mokou_id),
    (ACTION_TAG_HANDHOLD, fujiwara_no_mokou_id, kamishirasawa_keine_id),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469077804580967/keine-mokou-fluff-0003.png',
).with_action(
    ACTION_TAG_FLUFF, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469078345383986/keine-mokou-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kamishirasawa_keine_id, fujiwara_no_mokou_id),
    (ACTION_TAG_HANDHOLD, fujiwara_no_mokou_id, kamishirasawa_keine_id),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469079083847720/keine-mokou-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469080509648958/keine-mokou-fluff-0002.png',
).with_action(
    ACTION_TAG_FLUFF, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469080509648958/keine-mokou-fluff-0002.png',
).with_action(
    ACTION_TAG_FLUFF, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469110637334528/koishi-satori-hug-0009.png',
).with_actions(
    (ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id),
    (ACTION_TAG_HUG, komeiji_satori_id, komeiji_koishi_id),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469111044313140/tsukasa-kon-stare-0000.png',
).with_actions(
    (ACTION_TAG_KON, kudamaki_tsukasa_id, 0),
    (ACTION_TAG_STARE, kudamaki_tsukasa_id, 0),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469111400824886/kyouko-mamizou-fluff-0001.png',
).with_action(
    ACTION_TAG_FLUFF, kasodani_kyouko_id, futatsuiwa_mamizou_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284469111686168606/seiga-yoshika-pat-0002.png',
).with_action(
    ACTION_TAG_PAT, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284470166004174912/keine-mokou-hug-0005.png',
).with_actions(
    (ACTION_TAG_HUG, kamishirasawa_keine_id, fujiwara_no_mokou_id),
    (ACTION_TAG_HUG, fujiwara_no_mokou_id, kamishirasawa_keine_id),
).with_creator(
    'itomugi-kun',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284475400101298176/keine-mokou-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284475878365204492/keine-mokou-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'itomugi-kun',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284476440556994681/keine-mokou-fluff-0001.png',
).with_action(
    ACTION_TAG_FLUFF, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474762474688554/flandre-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474761937686601/chimata-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, tenkyuu_chimata_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474762957029407/okina-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, matara_okina_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474793055223818/mokou-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474793843757076/yuuma-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, toutetsu_yuuma_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474794825486368/okuu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, reiuji_utsuho_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474796230578176/sakuya-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474795475599380/keine-mokou-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, kamishirasawa_keine_id, 0),
    (ACTION_TAG_STARE, fujiwara_no_mokou_id, 0),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474764404195370/keine-mokou-stare-0001.png',
).with_actions(
    (ACTION_TAG_STARE, kamishirasawa_keine_id, 0),
    (ACTION_TAG_STARE, fujiwara_no_mokou_id, 0),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474764064194641/keine-mokou-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284474763472801803/keine-mokou-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284521693666345112/keine-blush-stare-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, kamishirasawa_keine_id, 0),
    (ACTION_TAG_STARE, kamishirasawa_keine_id, 0),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926692355477637/keine-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926693164847245/kaguya-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, houraisan_kaguya_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926693852844063/mayumi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, joutouguu_mayumi_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926694251171871/mokou-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926694586843206/keine-mokou-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_character(
    kamishirasawa_keine_id,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926714216185936/keine-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926713867931822/keine-mokou-stare-0004.png',
).with_actions(
    (ACTION_TAG_STARE, kamishirasawa_keine_id, 0),
    (ACTION_TAG_STARE, fujiwara_no_mokou_id, 0),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926714794872872/keine-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926695077580942/sekibanki-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926695794802729/letty-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, letty_whiterock_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926712592728208/okina-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, matara_okina_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926713138249728/star-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, star_sapphire_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926713511411773/futo-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, mononobe_no_futo_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1284926714522239037/tojiko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, soga_no_tojiko_id, 0,
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1288763851994824776/keine-mokou-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292573211837595669/flandre-koishi-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'ranka224',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292578376850341941/flandre-remilia-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'kutabireta inu',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292578377584214036/aya-momiji-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'kutabireta inu',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292578378423205970/patchouli-remilia-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, scarlet_remilia_id, patchouli_knowledge_id,
).with_creator(
    'kutabireta inu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292578379589226708/flandre-remilia-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, scarlet_flandre_id,
).with_creator(
    'kutabireta inu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292578380461641758/flandre-remilia-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'kutabireta inu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292578381333921862/flandre-koishi-handhold-0002.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'kutabireta inu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292581216171851880/flandre-koishi-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, scarlet_flandre_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292582158996607006/flandre-marisa-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, kirisame_marisa_id,
).with_creator(
    'mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604703489916970/keine-mokou-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604704462864384/meiling-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, hong_meiling_id, 0,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604724381749328/mystia-yuyuko-hug-nom-0000.png',
).with_actions(
    (ACTION_TAG_HUG, saigyouji_yuyuko_id, lorelei_mystia_id),
    (ACTION_TAG_NOM, saigyouji_yuyuko_id, lorelei_mystia_id),
).with_creator(
    'terrajin',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604724712833044/flandre-meiling-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, hong_meiling_id, scarlet_flandre_id,
).with_creator(
    'terrajin',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604725044449320/flandre-meiling-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, scarlet_flandre_id,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604725388378195/hijiri-nue-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, houjuu_nue_id, hijiri_byakuren_id,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604703821008898/shou-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, toramaru_shou_id, 0,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604704110678067/doremy-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604704794083338/hina-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604705234616330/kanako-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yasaka_kanako_id, 0,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604725707018281/yuuka-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'terrajin',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292604724088012841/kagerou-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'terrajin',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292606472357806090/kagerou-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'terrajin',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292746536450785313/flandre-okina-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, matara_okina_id, scarlet_flandre_id,
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292747961834541067/flandre-koishi-kiss-0010.png',
).with_action(
    ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'Amaoto',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292751339796959263/flandre-koishi-kiss-0011.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Hanuu',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292751339549491241/flandre-koishi-kiss-0012.png',
).with_action(
    ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'Hanuu',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292751340551798784/koishi-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, komeiji_koishi_id, 0,
).with_creator(
    'Hanuu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294656509841637456/keine-fluff_self-0000.png',
).with_action(
    ACTION_TAG_FLUFF_SELF, kamishirasawa_keine_id, kamishirasawa_keine_id,
).with_creator(
    'Hanuu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292880043885723712/flandre-koishi-kiss-0013.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Sekichun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292882604978081872/flandre-koishi-hug-0008.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Nasukon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292882605305233409/flandre-koishi-kiss-0014.png',
).with_action(
    ACTION_TAG_KISS, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'Nasukon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292882605825458176/flandre-koishi-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Nasukon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292882909107327149/flandre-koishi-pocky-0000.png',
).with_action(
    ACTION_TAG_POCKY, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Nasukon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292882606538625065/flandre-koishi-handhold-0003.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'Nasukon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292882606873903236/flandre-koishi-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'Nasukon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292885080225615953/flandre-koishi-kiss-0015.png',
).with_action(
    ACTION_TAG_KISS, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Mio/Mia',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292885972744405092/murasa-nue-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, murasa_minamitsu_id, houjuu_nue_id),
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, murasa_minamitsu_id),
).with_creator(
    'k0269323474256',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1292885973411037305/murasa-nue-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, murasa_minamitsu_id, houjuu_nue_id),
    (ACTION_TAG_KISS, houjuu_nue_id, murasa_minamitsu_id),
).with_creator(
    'k0269323474256',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585661994827787/reisen-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585666159644723/nue-stare-0055.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585671389810701/koishi-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585674812362773/doremy-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585679509983232/nue-stare-0048.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585685377814558/merlin-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, prismriver_merlin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585690062983209/junko-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585696870334535/shou-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, toramaru_shou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585700402069524/aya-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585709369364510/akyuu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hieda_no_akyuu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585712481669130/nue-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585719330967552/joon-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, yorigami_joon_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585723768541205/seija-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585729766129674/miko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, toyosatomimi_no_miko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585735965573140/sakuya-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585741342543892/futo-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, mononobe_no_futo_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585744899444778/nue-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585749072773201/youmu-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585755061977098/nue-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585759071731713/koishi-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585764310421584/kutaka-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, niwatari_kutaka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585769284993045/chimata-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, tenkyuu_chimata_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585775970586654/sagume-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585778479038494/sakuya-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585780702019715/satori-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585786573914163/hecatia-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585796019617832/mokou-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585802957000766/nue-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585808543551498/nue-stare-0033.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585814180827146/reimu-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585819717308447/tenshi-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, hinanawi_tenshi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585826021478470/shinmyoumaru-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, sukuna_shinmyoumaru_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585831176142898/kanako-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, yasaka_kanako_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585833776615424/nue-stare-0043.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585836284809258/nue-stare-0032.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585841917628447/alice-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, margatroid_alice_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585846506455051/chiruno-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, chiruno_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585851954855987/letty-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, letty_whiterock_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585857621233674/reimu-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585862473912363/mystia-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585867201155172/rumia-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585871189807125/seija-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585876474761256/keine-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585881138823188/suwako-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, moriya_suwako_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585885941305364/sekibanki-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585890663825449/nue-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585895676153888/flandre-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585900017254431/eiki-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585906648584243/nue-stare-0021.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585914709901362/koishi-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585920279937115/ichirin-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kumoi_ichirin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585924939812915/nue-stare-0049.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585930073505792/nue-stare-0026.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585936151318640/okuu-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, reiuji_utsuho_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585940853129216/seija-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585944422350849/saki-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kurokoma_saki_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585948230647859/tokiko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, tokiko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585951636684952/nue-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585956128526346/nue-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294601426739400797/satono-tmai-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, teireida_mai_id, 0),
    (ACTION_TAG_STARE, nishida_satono_id, 0),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585968342597674/komachi-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, onozuka_komachi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585972977041408/nue-stare-0034.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585977159024761/suwako-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, moriya_suwako_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585984046071818/reimu-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585986206011422/seija-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294585992312913961/ichirin-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kumoi_ichirin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586004300365864/parsee-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586009949966376/reimu-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586013238427669/parsee-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586025154183230/yachie-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kicchou_yachie_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586032779563019/satori-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586038672556042/nue-stare-0031.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586043848458331/nue-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586047178477588/nue-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586052828336212/suwako-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, moriya_suwako_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586058104766507/rumia-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586061217071136/seija-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586065998581820/hijiri-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hijiri_byakuren_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586071979393057/yuugi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hoshiguma_yuugi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586077121613926/nue-stare-0054.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586082842902609/wakasagihime-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, wakasagihime_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586085820731412/nue-stare-0027.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586089905979472/reimu-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586095912095785/zanmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, nippaku_zanmu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586101431799859/yuuma-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, toutetsu_yuuma_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586108021182516/flandre-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586114740584468/seija-stare-0020.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586119630880768/chimata-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, tenkyuu_chimata_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586127763902504/koishi-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586131601555456/sagume-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586135405924372/tenshi-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, hinanawi_tenshi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586139897892864/nue-stare-0041.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586145723908147/seija-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586151562121216/nue-stare-0051.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586154611642388/mystia-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586160546320415/kogasa-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586165114179595/seija-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586168457039995/koishi-satori-hug-0010.png',
).with_action(
    ACTION_TAG_HUG, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586170981879818/seija-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586176061046874/kagerou-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586180175921173/kogasa-nue-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, tatara_kogasa_id, houjuu_nue_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586184676409354/shou-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, toramaru_shou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586188241567805/kogasa-nue-handhold-0002.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586195623542794/sagume-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586199494885459/rumia-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586204024475658/nue-stare-0040.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586207547949066/nue-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586212039786497/kogasa-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586216737542154/seija-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586222639054869/aya-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586226002890783/reimu-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586229072855120/nue-stare-0037.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586233376215061/nue-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586238287745087/nue-stare-0019.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586241379205130/ringo-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, ringo_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586245279911936/remilia-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586251260989543/koishi-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586256369389569/kogasa-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586260622544937/murasa-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, murasa_minamitsu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586263361290271/seija-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586266221936660/nue-stare-0053.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586270479028325/nue-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586274270941214/nue-stare-0020.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586280491089991/eiki-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586287378141297/kagerou-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586293120139300/nue-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586299910717440/rumia-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586304524455936/doremy-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586308471164950/doremy-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586312178798632/clownpiece-hecatia-junko-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, lapislazuli_hecatia_id, clownpiece_id,
).with_characters(
    junko_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586317832720465/hina-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586329480298496/koishi-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586334840619110/orin-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586340352069692/koishi-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586343065653258/kogasa-nue-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586348681822268/kanako-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, yasaka_kanako_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586355212357672/clownpiece-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, clownpiece_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586362531676160/seija-stare-0023.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586367829082152/yamame-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kurodani_yamame_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294603810945105994/takane-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yamashiro_takane_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294601576350220298/satono-tmai-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, nishida_satono_id, teireida_mai_id),
    (ACTION_TAG_HUG, teireida_mai_id, nishida_satono_id),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586388192428082/flandre-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586394282430504/seija-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586401546833941/urumi-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, ushizaki_urumi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586408329154621/parsee-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586411877666826/nue-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586414981320714/nue-seija-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, houjuu_nue_id, 0),
    (ACTION_TAG_STARE, kijin_seija_id, 0),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586420677050378/nue-stare-0038.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586426091900958/koishi-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586430005444649/junko-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586434761523252/doremy-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586438666555475/seiga-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kaku_seiga_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586444475797626/miko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, toyosatomimi_no_miko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586449210904649/wakasagihime-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, wakasagihime_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586453317128223/kokoro-mamizou-fluff-0003.png',
).with_action(
    ACTION_TAG_FLUFF, hata_no_kokoro_id, futatsuiwa_mamizou_id,
).with_creator(
    'makuwauri',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586457960349790/nue-stare-0025.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586461789884466/satori-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586465350717470/keine-mokou-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'imonatsuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586468265627648/nue-stare-0056.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586473420689519/raiko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, horikawa_raiko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586479087190119/yukari-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, yakumo_yukari_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586482870190165/sekibanki-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586488973037598/yuyuko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586494220242964/remilia-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586499131506740/kogasa-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586503174950942/ichirin-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kumoi_ichirin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586505859174460/nue-stare-0024.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586510632423489/tsukasa-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kudamaki_tsukasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586516592525354/shion-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, yorigami_shion_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586521835274263/mystia-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586526407065620/megumu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, iizunamaru_megumu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586531872509993/youmu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586537450672179/reimu-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586541535920139/seija-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586546200117289/junko-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586552353030165/tokiko-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, tokiko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586557025488967/kogasa-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586562599714898/kutaka-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, niwatari_kutaka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586565116559370/marisa-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586569403138101/nazrin-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, nazrin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586573572276284/seija-stare-0019.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586577267326977/hatate-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, himekaidou_hatate_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586583550267482/shion-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yorigami_shion_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586586469765251/junko-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586590961602603/rumia-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586596900737054/kutaka-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, niwatari_kutaka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586602848522303/mokou-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586607394881648/koishi-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294608139034955776/lily_white-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, lily_white_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586617071276083/junko-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586622280728586/nue-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586627410235473/nue-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586631919239188/seija-stare-0021.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586637895991306/satori-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586644376059945/murasa-nue-handhold-0002.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, murasa_minamitsu_id),
    (ACTION_TAG_HANDHOLD, murasa_minamitsu_id, houjuu_nue_id),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586647886823444/kogasa-nue-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, tatara_kogasa_id, houjuu_nue_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586652576055306/komachi-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, onozuka_komachi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586657319948359/remilia-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586660536717352/parsee-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586665570009090/keine-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586670049525823/hecatia-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586674533367818/hecatia-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586678299856948/urumi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, ushizaki_urumi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586682196234300/seija-stare-0022.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586689410301962/mayumi-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, joutouguu_mayumi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586696788217917/eiki-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586701804601385/reimu-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586708204978266/remilia-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586716195258491/flandre-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586721106923570/nue-stare-0035.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586726790074459/nue-stare-0030.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586732011847680/chen-ran-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, chen_id, yakumo_ran_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586735984119839/seija-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586741457424425/reimu-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586744552947782/nue-stare-0036.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586749254897717/yachie-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kicchou_yachie_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586752480051200/koishi-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586758255611905/komachi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, onozuka_komachi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586762080944240/reimu-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586768833908790/koishi-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586773934182483/tokiko-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, tokiko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586777121718283/mokou-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586781320089711/remilia-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586786500182088/koishi-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586795165487114/junko-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586803780718702/eiki-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586807442210816/clownpiece-hecatia-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, lapislazuli_hecatia_id, clownpiece_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586813154983988/aya-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586818435743764/mystia-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586824936788061/reimu-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586828187373628/nue-stare-0047.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586837649719318/tenshi-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, hinanawi_tenshi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586845824417792/joon-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yorigami_joon_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586851620945921/kogasa-nue-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586857236992041/sanae-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586862513688586/nue-seija-stare-0001.png',
).with_actions(
    (ACTION_TAG_STARE, houjuu_nue_id, 0),
    (ACTION_TAG_STARE, kijin_seija_id, 0),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586868167344188/seija-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586874903658569/aya-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586880377225216/seija-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586886328946770/nazrin-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, nazrin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586892389580911/letty-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, letty_whiterock_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586899092082772/wakasagihime-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, wakasagihime_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586905760895009/seija-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586910911758389/parsee-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586916485857372/flandre-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586921112043610/nue-stare-0050.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586927399436309/kogasa-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586933212876800/koishi-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586938187317288/sagume-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586941869654017/kogasa-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586947229978644/mystia-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586951994839041/doremy-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586956117970995/nue-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586962585452605/flandre-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586968977575957/hina-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294609359610974249/futo-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, mononobe_no_futo_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586979488497698/hecatia-junko-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, lapislazuli_hecatia_id, junko_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586984878051339/flandre-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586989915541576/seija-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586993505734740/yuuka-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294586996853047296/hina-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587003114881126/eiki-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587008500498462/larva-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, eternity_larva_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587016272547841/satori-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587022434111519/ran-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yakumo_ran_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587029765754931/letty-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, letty_whiterock_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587038699356223/yuuka-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587044789485590/kogasa-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587048170229812/nue-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587052708597841/reimu-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)


TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587058374971412/kutaka-urumi-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, ushizaki_urumi_id, niwatari_kutaka_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587061839597619/yukari-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yakumo_yukari_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587066008473661/yachie-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kicchou_yachie_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587070848827402/clownpiece-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, clownpiece_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587074367852606/nazrin-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, nazrin_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587076620320778/hecatia-junko-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, lapislazuli_hecatia_id, junko_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587081724530729/mystia-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587086371815444/nue-stare-0046.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587091837124679/reisen-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587096773955668/nue-stare-0052.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587110074089473/eiki-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587115002400831/nue-stare-0029.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587120974827530/nue-stare-0023.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587125378842664/nue-stare-0044.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587130156158996/mokou-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587136821166141/eiki-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587141250220042/yuyuko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587147004674091/yachie-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kicchou_yachie_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587151446704179/hecatia-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587156865749073/seiran-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, seiran_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587164058714164/sanae-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587169188479078/koishi-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294605494253518859/aya-chiruno-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, shameimaru_aya_id, chiruno_id,
).with_creator(
    'roke (taikodon)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587178533519442/flandre-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587183235338296/remilia-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587188452917258/minoriko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, aki_minoriko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587195704873062/kutaka-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, niwatari_kutaka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587200666861578/reimu-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587203967651893/yuuka-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587209646608404/mystia-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587217267654709/tokiko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, tokiko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587227476725830/flandre-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587235017949194/remilia-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587241594617877/okuu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, reiuji_utsuho_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587245256245288/kogasa-nue-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, houjuu_nue_id, tatara_kogasa_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587249735766078/nue-stare-0045.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587255306059787/yachie-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kicchou_yachie_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587261106651169/aya-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587264080547911/rumia-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587269654773790/shizuha-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, aki_shizuha_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587274272444416/seija-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587279511388160/shizuha-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, aki_shizuha_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587284439437382/kogasa-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587294539452456/yuuka-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587298842673202/koishi-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587302357630998/remilia-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587307868950528/sanae-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587310322749440/mayumi-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, joutouguu_mayumi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587314026319872/keine-mokou-stare-0002.png',
).with_actions(
    (ACTION_TAG_STARE, kamishirasawa_keine_id, 0),
    (ACTION_TAG_STARE, fujiwara_no_mokou_id, 0),
).with_creator(
    'itomugi-kun',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587318728003645/nue-stare-0028.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587324088455240/nue-stare-0022.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587329658490931/doremy-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587333630361641/patchouli-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, patchouli_knowledge_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587337883521095/chiruno-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, chiruno_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587342006517770/mokou-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587346133712987/seija-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587349925363803/sakuya-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587354572656660/mystia-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, lorelei_mystia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587365133783050/sakuya-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587371928686624/kokoro-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, hata_no_kokoro_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587377645387888/koishi-satori-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_satori_id, 0),
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587384964317266/okina-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, matara_okina_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587389054029856/nue-stare-0039.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587392526778368/koishi-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587399577407551/flandre-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587403708923924/flandre-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587409068986388/junko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587413808545842/kogasa-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294595221283278930/mishagujo-suwako-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, moriya_suwako_id, 0,
).with_character(
    mishaguji_id,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587425833746442/patchouli-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, patchouli_knowledge_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587431093276754/lyrica-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, prismriver_lyrica_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587438299353149/yuuma-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, toutetsu_yuuma_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587443760336896/nue-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587448323473509/nue-stare-0042.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587452358660177/junko-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, junko_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587459019079680/murasa-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, murasa_minamitsu_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587468963774536/hecatia-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587473917378641/sagume-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294587476815515680/flandre-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'ichirugi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946959898968075/sakuya-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946964068368384/koishi-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946966513385472/nue-stare-0070.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946969982074880/nue-stare-0062.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946973312614411/nue-stare-0071.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946976965591091/kyouko-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kasodani_kyouko_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946981629919292/kogasa-nue-hug-0002.png',
).with_actions(
    (ACTION_TAG_HUG, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HUG, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946985639415879/kosuzu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, motoori_kosuzu_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946990760787998/youmu-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946993075916882/satori-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294946998692352021/seija-stare-0025.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947004128034886/nue-stare-0072.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507457132117622854/nue-eat-stare-0000.png',
).with_action(
    ACTION_TAG_EAT, houjuu_nue_id, houjuu_nue_id,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947011266609192/koishi-stare-0021.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947017075851348/nue-stare-0059.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947020578230332/nue-cry-0000.png',
).with_action(
    ACTION_TAG_CRY, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947024579334235/kutaka-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, niwatari_kutaka_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947028157333556/nue-stare-0068.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507458661604134963/suika-eat-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, ibuki_suika_id, 0),
    (ACTION_TAG_EAT, ibuki_suika_id, ibuki_suika_id),
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947036235567165/seija-stare-0024.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947041063207032/sanae-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947044472913973/nue-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947047245348906/alice-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, margatroid_alice_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947051821338644/nue-stare-0061.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947057039315025/nue-stare-0057.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947060101025874/nue-stare-0073.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947062290448384/kogasa-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, tatara_kogasa_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947066509922366/nue-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947070280470608/nue-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947074080637018/seija-stare-0026.png',
).with_action(
    ACTION_TAG_STARE, kijin_seija_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947078367084597/marisa-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947081986899968/nue-stare-0064.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947084566396958/nue-stare-0067.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947089758814271/flandre-stare-0019.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947093810647114/nue-stare-0063.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947099414237184/flandre-stare-0020.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947103663198268/tmiko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, toyosatomimi_no_miko_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947107530084454/sanae-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947109740740682/koishi-stare-0019.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947114274787358/koishi-stare-0020.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947119777583134/nue-stare-0069.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947124039127083/iku-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, nagae_iku_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947128204070972/kogasa-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947131681148991/nue-stare-0060.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947134722019358/flandre-stare-0021.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947140681994280/sekibanki-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947143534252123/kogasa-nue-hug-0003.png',
).with_actions(
    (ACTION_TAG_HUG, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HUG, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947149120933949/marisa-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947152379772938/remilia-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947155492081706/chiruno-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, chiruno_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1294947160181440512/nue-stare-0065.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'kisamu (ksmz)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300132474818662450/chen-ran-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, yakumo_ran_id, chen_id,
).with_creator(
    'mizuga',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300133856183193741/mokou-mystia-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, fujiwara_no_mokou_id, lorelei_mystia_id),
    (ACTION_TAG_HUG, lorelei_mystia_id, fujiwara_no_mokou_id),
).with_creator(
    'makoto jon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300133857932345405/alice-mokou-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, fujiwara_no_mokou_id, margatroid_alice_id),
    (ACTION_TAG_HUG, margatroid_alice_id, fujiwara_no_mokou_id),
).with_creator(
    'makoto jon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188758439624839/koakuma-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, koakuma_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188764492140564/sakuya-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188770330480711/kokoro-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, hata_no_kokoro_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188773908349028/alice-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, margatroid_alice_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188775619493999/sekibanki-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188785950199879/meiling-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hong_meiling_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188791071440896/meiling-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, hong_meiling_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188797136535552/meiling-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, hong_meiling_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188805210574889/meiling-sakuya-hug-0002.png',
).with_actions(
    (ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id),
    (ACTION_TAG_HUG, izayoi_sakuya_id, hong_meiling_id),
).with_creator(
    'risui (suzu rks_id)',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188810428158032/tmiko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, toyosatomimi_no_miko_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188814777778316/nue-stare-0058.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188818263117865/marisa-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188820393824397/nitori-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kawashiro_nitori_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188833056292864/hina-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188836638490756/miyoi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, okunoda_miyoi_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188841902211102/koakuma-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, koakuma_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188852576583742/hina-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188860176666824/alice-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, margatroid_alice_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188864647921734/meiling-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, hong_meiling_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188868410216549/meiling-sakuya-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188872843591751/marisa-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188879827243048/flandre-remilia-hug-0006.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id),
    (ACTION_TAG_HUG, scarlet_remilia_id, scarlet_flandre_id),
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188886659629178/komachi-eiki-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, onozuka_komachi_id, shiki_eiki_yamaxanadu_id,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188891508375693/sanae-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kochiya_sanae_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188906221736017/kagerou-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188910286147668/youmu-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1300188916376277096/saki-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kurokoma_saki_id, 0,
).with_creator(
    'risui (suzu rks_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308902156396527719/tsukasa-kon-0023.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'kamenozoki momomo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308902162184798238/meira-reimu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, meira_id,
).with_creator(
    'kamenozoki momomo',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308903288044912750/marisa-rinnosuke-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, morichika_rinnosuke_id,
).with_creator(
    'akasata',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308903292251668602/meira-reimu-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, meira_id,
).with_creator(
    'akasata',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916621750042755/aya-reimu-cosplay-0000.png',
).with_actions(
    (ACTION_TAG_COSPLAY, hakurei_reimu_id, shameimaru_aya_id),
    (ACTION_TAG_COSPLAY, hakurei_reimu_id, shameimaru_aya_id),
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916626506383432/aya-reimu-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, shameimaru_aya_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916632827199569/aya-reimu-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, hakurei_reimu_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916637826547762/aya-reimu-kiss-0003.png',
).with_action(
    ACTION_TAG_KISS, hakurei_reimu_id, shameimaru_aya_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916641840762910/aya-reimu-hug-0004.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, shameimaru_aya_id),
    (ACTION_TAG_HUG, shameimaru_aya_id, hakurei_reimu_id),
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916645791666268/aya-reimu-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, shameimaru_aya_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916651420549120/aya-reimu-hug-0003.png',
).with_actions(
    (ACTION_TAG_HUG, hakurei_reimu_id, shameimaru_aya_id),
    (ACTION_TAG_HUG, shameimaru_aya_id, hakurei_reimu_id),
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916656042676316/aya-reimu-lap_sleep-0002.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hakurei_reimu_id, shameimaru_aya_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916666834485361/eiki-komachi-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, shiki_eiki_yamaxanadu_id, onozuka_komachi_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916673096712192/aya-reimu-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hakurei_reimu_id, shameimaru_aya_id,
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1308916678469488731/aya-reimu-kiss-0002.png',
).with_actions(
    (ACTION_TAG_KISS, hakurei_reimu_id, shameimaru_aya_id),
    (ACTION_TAG_KISS, shameimaru_aya_id, hakurei_reimu_id),
).with_creator(
    'chilwell seele',
).with_editor(
    'HuyaneMatsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417556539048198307/flandre-koishi-handhold-0004.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'shelbop',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417559666644488193/marisa-yuuka-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, kazami_yuuka_id, kirisame_marisa_id,
).with_creator(
    'shino (mijinko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417559672252272803/flandre-koishi-marisa-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, komeiji_koishi_id, kirisame_marisa_id,
).with_character(
    scarlet_flandre_id,
).with_creator(
    'shino (mijinko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417559677239169114/kanako-reimu-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, yasaka_kanako_id, hakurei_reimu_id,
).with_creator(
    'shino (mijinko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417559680334696458/koishi-satori-hug-0011.png',
).with_action(
    ACTION_TAG_HUG, komeiji_satori_id, komeiji_koishi_id,
).with_creator(
    'shino (mijinko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417559685036511452/kanako-sanae-suwako-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, moriya_suwako_id, kochiya_sanae_id),
    (ACTION_TAG_HUG, yasaka_kanako_id, kochiya_sanae_id),
).with_creator(
    'shino (mijinko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417560764109033512/koishi-satori-hug-0012.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'shino (mijinko)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417562845091991795/flandre-koishi-handhold-0005.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'nawo (peace)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417562848833310780/meiling-remilia-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hong_meiling_id, scarlet_remilia_id,
).with_creator(
    'nawo (peace)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417562854537695273/meiling-sakuya-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'nawo (peace)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417565348257071104/flandre-remilia-hug-0007.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id),
    (ACTION_TAG_HUG, scarlet_remilia_id, scarlet_flandre_id),
).with_creator(
    'Kurose Itsuka (黒瀬いつか)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417565355639050402/keine-mokou-hug-0007.png',
).with_action(
    ACTION_TAG_HUG, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'Kurose Itsuka (黒瀬いつか)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417565360055521370/koishi-satori-hug-0013.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'Kurose Itsuka (黒瀬いつか)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417565365113979071/reimu-yukari-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hakurei_reimu_id, yakumo_yukari_id),
    (ACTION_TAG_HANDHOLD, yakumo_yukari_id, hakurei_reimu_id),
).with_creator(
    'Kurose Itsuka (黒瀬いつか)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417565369471733861/flandre-koishi-handhold-0006.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
).with_creator(
    'Kurose Itsuka (黒瀬いつか)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417751114933211187/chen-ran-pat-0004.png',
).with_action(
    ACTION_TAG_PAT, yakumo_ran_id, chen_id,
).with_creator(
    'Asa (麻)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417751120943775817/flandre-remilia-hug-0008.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id),
    (ACTION_TAG_HUG, scarlet_remilia_id, scarlet_flandre_id),
).with_creator(
    'Asa (麻)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417751124915781652/flandre-koishi-handhold-0007.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Asa (麻)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417751771517943901/flandre-koishi-handhold-0008.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Zetz',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754577997922335/alice-marisa-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_HANDHOLD, margatroid_alice_id, kirisame_marisa_id),
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754583823941632/alice-marisa-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_HANDHOLD, margatroid_alice_id, kirisame_marisa_id),
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754590153277440/alice-reimu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hakurei_reimu_id, margatroid_alice_id,
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754597023420538/alice-marisa-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754600722927658/alice-marisa-hug-0009.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754603276992605/alice-koakuma-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, koakuma_id, margatroid_alice_id),
    (ACTION_TAG_HANDHOLD, margatroid_alice_id, koakuma_id),
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754605575471215/alice-marisa-hug-0008.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754609790746654/alice-reimu-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, hakurei_reimu_id, margatroid_alice_id,
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754613712424960/alice-marisa-kiss-0005.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, margatroid_alice_id,
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754617621778503/alice-marisa-hug-0007.png',
).with_actions(
    (ACTION_TAG_HUG, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_HUG, margatroid_alice_id, kirisame_marisa_id),
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754619848691873/flandre-koishi-handhold-0009.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754627285192774/alice-hina-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kagiyama_hina_id, margatroid_alice_id),
    (ACTION_TAG_HANDHOLD, margatroid_alice_id, kagiyama_hina_id),
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417754632188330125/alice-mokou-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, fujiwara_no_mokou_id, margatroid_alice_id
).with_creator(
    'Tsuno no hito (角人)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417756734755307540/alice-flandre-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, margatroid_alice_id, scarlet_flandre_id),
    (ACTION_TAG_HUG, scarlet_flandre_id, margatroid_alice_id),
).with_creator(
    'Mizuki (みずき)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417756738718928977/flandre-remilia-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'Mizuki (みずき)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417756750542536785/flandre-koishi-handhold-0010.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Mizuki (みずき)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417757567568052305/flandre-koishi-handhold-0011.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Shiran (シラン)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417758150718918759/flandre-koishi-handhold-0012.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Robegya (ロベギャ)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417758713636327464/flandre-koishi-handhold-0013.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Soku',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417759473841213550/flandre-koishi-handhold-0014.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, scarlet_flandre_id),
    (ACTION_TAG_HANDHOLD, scarlet_flandre_id, komeiji_koishi_id),
).with_creator(
    'Tsuyuji Shigure (露路しぐれ)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417760545288880158/koishi-kokoro-handhold-0001.png',
).with_action(
    ACTION_TAG_HANDHOLD, komeiji_koishi_id, hata_no_kokoro_id,
).with_creator(
    'sameduma',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417762586052657282/maribel-renko-hug-0008.png',
).with_actions(
    (ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id),
).with_creator(
    'Yurerugin (銀木犀)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417762591081762846/junko-reisen-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, junko_id, inaba_udongein_reisen_id),
    (ACTION_TAG_HANDHOLD, inaba_udongein_reisen_id, junko_id),
).with_creator(
    'Yurerugin (銀木犀)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769611390091343/eirin-reisen-tewi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, inaba_tewi_id, yagokoro_eirin_id,
).with_character(
    inaba_udongein_reisen_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769616515534910/keine-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, kamishirasawa_keine_id, kamishirasawa_keine_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769620865290280/minoriki-shizuha-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, aki_minoriko_id, aki_shizuha_id),
    (ACTION_TAG_HANDHOLD, aki_shizuha_id, aki_minoriko_id),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769626179207339/momiji-nitori-rawr-0000.png',
).with_actions(
    (ACTION_TAG_RAWR, inubashiri_momiji_id, 0),
    (ACTION_TAG_RAWR, kawashiro_nitori_id, 0),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769630465785960/eiki-komachi-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, shiki_eiki_yamaxanadu_id, onozuka_komachi_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769637772267581/tenshi-yorohime-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, hinanawi_tenshi_id, watatsuki_no_yorihime_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769641996058704/hatate-hecatia-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, himekaidou_hatate_id, lapislazuli_hecatia_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769646299414621/eirin-kaguya-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, houraisan_kaguya_id, yagokoro_eirin_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769652876214385/ran-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_ran_id, konpaku_youmu_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769664888574104/yukari-yuyuko-handhold-hug-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, saigyouji_yuyuko_id, yakumo_yukari_id),
    (ACTION_TAG_HUG, saigyouji_yuyuko_id, yakumo_yukari_id),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417772317312028712/eirin-tewi-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, inaba_tewi_id, yagokoro_eirin_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417771887014187028/yukari-yuyuko-pocky-0000.png',
).with_actions(
    (ACTION_TAG_POCKY, saigyouji_yuyuko_id, yakumo_yukari_id),
    (ACTION_TAG_POCKY, yakumo_yukari_id, saigyouji_yuyuko_id),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769679442808872/sanae-youmu-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kochiya_sanae_id, konpaku_youmu_id),
    (ACTION_TAG_HANDHOLD, konpaku_youmu_id, kochiya_sanae_id),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769682877939773/keine-mokou-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769687206334484/toyohime-yorihime-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, watatsuki_no_toyohime_id, watatsuki_no_yorihime_id),
    (ACTION_TAG_HANDHOLD, watatsuki_no_yorihime_id, watatsuki_no_toyohime_id),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769691790704670/keine-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, kamishirasawa_keine_id, kamishirasawa_keine_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769694395367454/eirin-tewi-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, inaba_tewi_id, yagokoro_eirin_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769698807910430/reisen-youmu-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, inaba_udongein_reisen_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769703497269278/eirin-kaguya-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, houraisan_kaguya_id, yagokoro_eirin_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769707842437191/keine-mokou-hug-0008.png',
).with_action(
    ACTION_TAG_HUG, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769712959361034/yukari-yuuka-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, yakumo_yukari_id, kazami_yuuka_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769718139326525/kaguya-reisen-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, inaba_udongein_reisen_id, houraisan_kaguya_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769721780240384/youmu-yuyuko-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769724678242345/kanako-yuyuko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, saigyouji_yuyuko_id, yasaka_kanako_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769734304170074/eirin-medi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yagokoro_eirin_id, medicine_melancholy_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769740100964406/yukari-yuyuko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, yakumo_yukari_id, saigyouji_yuyuko_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769746086236242/yukari-yuyuko-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, saigyouji_yuyuko_id, yakumo_yukari_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769751249293432/aya-sanae-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kochiya_sanae_id, shameimaru_aya_id),
    (ACTION_TAG_HUG, shameimaru_aya_id, kochiya_sanae_id),
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769756622065785/keine-mokou-lick-0001.png',
).with_action(
    ACTION_TAG_LICK, fujiwara_no_mokou_id, kamishirasawa_keine_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417769762003619910/sanae-suwako-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, moriya_suwako_id, kochiya_sanae_id,
).with_creator(
    'Unya',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788275661475850/reisen-tewi-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, inaba_udongein_reisen_id, inaba_tewi_id,
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788281646612570/medi-yuuka-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, kazami_yuuka_id, medicine_melancholy_id,
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788285916549150/orin-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kaenbyou_rin_id, kaenbyou_rin_id,
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788289578045481/keine-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, kamishirasawa_keine_id, kamishirasawa_keine_id,
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788296351711273/momiji-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, inubashiri_momiji_id, 0,
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788304006578269/aya-momiji-bully-murder-0000.png',
).with_actions(
    (ACTION_TAG_BULLY, shameimaru_aya_id, inubashiri_momiji_id),
    (ACTION_TAG_MURDER, inubashiri_momiji_id, shameimaru_aya_id),
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417788310528589895/keine-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kamishirasawa_keine_id, kamishirasawa_keine_id,
).with_character(
    kamishirasawa_keine_id,
).with_creator(
    'Mata (matasoup)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417789620288094358/kogasa-nue-handhold-0003.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Moura (kenyuugetu)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921806463008958/meiling-yachie-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hong_meiling_id, kicchou_yachie_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921814293905578/aya-chiruno-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, shameimaru_aya_id, chiruno_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921820551811212/aya-chiruno-handhold-0003.png',
).with_action(
    ACTION_TAG_HANDHOLD, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417923397173776494/aya-chiruno-hug-kiss-0006.png',
).with_actions(
    (ACTION_TAG_HUG, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_HUG, shameimaru_aya_id, chiruno_id),
    (ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_KISS, shameimaru_aya_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417923798312685723/chiruno-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507461743436370130/chiruno-remilia-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, chiruno_id, chiruno_id,
).with_character(
    scarlet_remilia_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921847621582878/ran-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, yakumo_ran_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509102958112145428/aya-chiruno-dance_with-0000.png',
).with_actions(
    (ACTION_TAG_DANCE_WITH, shameimaru_aya_id, chiruno_id),
    (ACTION_TAG_DANCE_WITH, chiruno_id, shameimaru_aya_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921859801972896/aya-chiruno-handhold-0002.png',
).with_action(
    ACTION_TAG_HANDHOLD, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921868970594334/chiruno-suwako-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, moriya_suwako_id, chiruno_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921874876436601/chiruno-suwako-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, chiruno_id, moriya_suwako_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921884145717389/aya-chiruno-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_HANDHOLD, shameimaru_aya_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921888826425435/chiruno-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921902978273381/chiruno-remilia-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, chiruno_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921909403816046/aya-chiruno-handhold-0001.png',
).with_action(
    ACTION_TAG_HANDHOLD, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921914529120308/chiruno-komachi-orin-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, chiruno_id, onozuka_komachi_id,
).with_character(
    kaenbyou_rin_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921918169907262/chiruno-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921923530358794/alice-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, margatroid_alice_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921926763905045/chiruno-okuu-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, chiruno_id, reiuji_utsuho_id),
    (ACTION_TAG_HUG, reiuji_utsuho_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921930262220910/chiruno-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921934187827371/reimu-yukari-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, hakurei_reimu_id, yakumo_yukari_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921941016412180/chiruno-yukari-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, yakumo_yukari_id, chiruno_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921945550327882/aya-chiruno-hug-0005.png',
).with_action(
    ACTION_TAG_HUG, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921949761540156/chiruno-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921952227786864/chiruno-patchouli-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, chiruno_id, patchouli_knowledge_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921956379889724/aya-chiruno-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921958842073338/aya-chiruno-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1505237992086831274/chiruno-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921974214197360/meiling-yachie-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hong_meiling_id, kicchou_yachie_id),
    (ACTION_TAG_HANDHOLD, kicchou_yachie_id, hong_meiling_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921978538659892/chiruno-dance-0000.png',
).with_action(
    ACTION_TAG_DANCE, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1505238298971340860/chiruno-koishi-rawr-0000.png',
).with_actions(
    (ACTION_TAG_NYAN, chiruno_id, 0),
    (ACTION_TAG_NYAN, komeiji_koishi_id, 0),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417921994975871128/meiling-yachie-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hong_meiling_id, kicchou_yachie_id),
    (ACTION_TAG_HANDHOLD, kicchou_yachie_id, hong_meiling_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922001208873012/flandre-meiling-yachie-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, hong_meiling_id, kicchou_yachie_id),
    (ACTION_TAG_HUG, scarlet_flandre_id, kicchou_yachie_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922006279786586/aya-chiruno-kiss-0003.png',
).with_action(
    ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922011006500914/chiruno-yuuka-kiss-lap_sleep-0000.png',
).with_actions(
    (ACTION_TAG_KISS, kazami_yuuka_id, chiruno_id),
    (ACTION_TAG_LAP_SLEEP, chiruno_id, kazami_yuuka_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922015817633905/chiruno-cry-0000.png',
).with_action(
    ACTION_TAG_CRY, chiruno_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922019671933070/aya-chiruno-kiss-0005.png',
).with_actions(
    (ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_KISS, shameimaru_aya_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922023870435389/chiruno-nitori-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chiruno_id, kawashiro_nitori_id),
    (ACTION_TAG_HANDHOLD, kawashiro_nitori_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417928156005929090/aya-chiruno-hug-kiss-0007.png',
).with_actions(
    (ACTION_TAG_HUG, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_HUG, shameimaru_aya_id, chiruno_id),
    (ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_KISS, shameimaru_aya_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922031986540605/eirin-keine-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kamishirasawa_keine_id, yagokoro_eirin_id),
    (ACTION_TAG_HANDHOLD, yagokoro_eirin_id, kamishirasawa_keine_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922035140530277/aya-chiruno-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922039498412132/komachi-yuuka-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, onozuka_komachi_id, kazami_yuuka_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922042631688343/eirin-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, yagokoro_eirin_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922047316721664/chiruno-suwako-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, chiruno_id, moriya_suwako_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922054258425919/momiji-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, inubashiri_momiji_id, 0,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922059505369139/aya-chiruno-kiss-0004.png',
).with_actions(
    (ACTION_TAG_KISS, chiruno_id, shameimaru_aya_id),
    (ACTION_TAG_KISS, shameimaru_aya_id, chiruno_id),
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417922062957412452/chiruno-suwako-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, chiruno_id, moriya_suwako_id,
).with_creator(
    'Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507460157481680966/marisa-nitori-eat-0000.png',
).with_actions(
    (ACTION_TAG_EAT, kawashiro_nitori_id, kawashiro_nitori_id),
    (ACTION_TAG_EAT, kirisame_marisa_id, kirisame_marisa_id),
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939803684732948/alice-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, margatroid_alice_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508002936050028615/futo-cry_on-0001.png',
).with_action(
    ACTION_TAG_CRY, mononobe_no_futo_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939812404433108/koishi-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939820264689807/murasa-shou-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, murasa_minamitsu_id, toramaru_shou_id),
    (ACTION_TAG_HANDHOLD, toramaru_shou_id, murasa_minamitsu_id),
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939824782086316/futo-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, mononobe_no_futo_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939838728015882/sariel-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, sariel_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939848207142912/dai-chiruno-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chiruno_id, daiyousei_id),
    (ACTION_TAG_HANDHOLD, daiyousei_id, chiruno_id),
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939854284558397/elis-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, elis_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939862337749084/reisen-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939867597410354/futo-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, mononobe_no_futo_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1417939871942836244/chiruno-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, chiruno_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508002935705964666/futo-cry_on-0000.png',
).with_action(
    ACTION_TAG_CRY_ON, mononobe_no_futo_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497811913117766/kogasa-nue-hug-0007.png',
).with_action(
    ACTION_TAG_HUG, tatara_kogasa_id, houjuu_nue_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497816812195912/kogasa-nue-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, houjuu_nue_id, tatara_kogasa_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497822533095514/kogasa-nue-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, houjuu_nue_id, tatara_kogasa_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497827952394310/kogasa-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497836961628210/asama-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, yuiman_asama_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497842116427887/kogasa-nue-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_KISS, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497847359180810/kogasa-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, tatara_kogasa_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497851356479538/kogasa-nue-handhold-0004.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497857652002816/hijiri-kogasa-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hijiri_byakuren_id, tatara_kogasa_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497865323642950/kogasa-nue-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, tatara_kogasa_id, houjuu_nue_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497871103135785/koishi-satori-hug-0014.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497876291752026/kogasa-nue-hug-0005.png',
).with_actions(
    (ACTION_TAG_HUG, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HUG, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497884709584990/asama-ariya-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, iwanaga_ariya_id, yuiman_asama_id),
    (ACTION_TAG_HANDHOLD, yuiman_asama_id, iwanaga_ariya_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497889260273715/kogasa-nue-handhold-0005.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497893966413885/kogasa-nue-hug-0006.png',
).with_action(
    ACTION_TAG_HUG, houjuu_nue_id, tatara_kogasa_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497899821666475/chiyari-yuuma-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, tenkajin_chiyari_id, toutetsu_yuuma_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497909300793387/asama-ariya-handhold-0001.png',
).with_action(
    ACTION_TAG_HANDHOLD, iwanaga_ariya_id, yuiman_asama_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497917269835847/kogasa-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497928363773962/kogasa-nue-handhold-0007.png',
).with_action(
    ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497938362994798/kogasa-nue-handhold-0006.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497944608575578/flandre-stare-0022.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497951235575849/kogasa-nue-handhold-0008.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, houjuu_nue_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, houjuu_nue_id),
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497959976243330/kogasa-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497965060001833/kogasa-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497970869108806/doremy-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497977982648330/nue-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, houjuu_nue_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497983820988416/koishi-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1418497990603182130/koishi-stare-0022.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'Blue Hawaii KGS (ぶるーはわい)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447229989178314936/kagerou-awoo-0000.png',
).with_action(
    ACTION_TAG_AWOO, imaizumi_kagerou_id, 0,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447229994471391322/reisen-tewi-carry-0001.png',
).with_action(
    ACTION_TAG_CARRY, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447229999764738270/chiyari-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, tenkajin_chiyari_id, 0,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230003929419838/meiling-sakuya-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230009944309874/hina-tenshi-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kagiyama_hina_id, hinanawi_tenshi_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230016353079440/reisen-tewi-carry-0002.png',
).with_action(
    ACTION_TAG_CARRY, inaba_udongein_reisen_id, inaba_tewi_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230021767925800/marisa-meiling-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, hong_meiling_id, kirisame_marisa_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230028210507817/momiji-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, 0, inubashiri_momiji_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230033394667590/orin-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, kaenbyou_rin_id, 0,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230037752418334/koishi-orin-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, komeiji_koishi_id, kaenbyou_rin_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230043771371605/reisen-tewi-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, inaba_udongein_reisen_id, inaba_tewi_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230048091508869/chen-ran-yukari-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, chen_id, yakumo_ran_id,
).with_character(
    yakumo_yukari_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230053653151908/dai-rumia-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, daiyousei_id, rumia_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230061840171149/kogasa-remilia-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, scarlet_remilia_id, tatara_kogasa_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230065678225671/reisen-tewi-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230072603021454/reisen-tewi-lap_sleep-0001.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230076424032549/kaguya-reisen-tewi-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, inaba_tewi_id, inaba_udongein_reisen_id,
).with_character(
    houraisan_kaguya_id,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447230080328663081/mystia-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, lorelei_mystia_id, 0,
).with_creator(
    'shirosato',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236717445906555/marisa-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236722101452942/remilia-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, scarlet_remilia_id, 0,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236725196718121/remilia-sakuya-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, scarlet_remilia_id, izayoi_sakuya_id,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236728510353459/sakuya-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236730829934602/sakuya-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236733639983269/meiling-sakuya-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, hong_meiling_id, izayoi_sakuya_id,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447236736882184384/okuu-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, reiuji_utsuho_id, 0,
).with_creator(
    'nove (legge)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447237610421354516/keine-mokou-peg-0001.png',
).with_action(
    ACTION_TAG_PEG, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'rui (t kimi_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447246351367930156/kogasa-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, tatara_kogasa_id, 0,
).with_creator(
    'cloneko (zelmeledf2)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447246353875865730/momiji-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, inubashiri_momiji_id, 0,
).with_creator(
    'cloneko (zelmeledf2)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447246366194536448/alice-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, margatroid_alice_id, 0,
).with_creator(
    'cloneko (zelmeledf2)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447246371546464266/youmu-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'cloneko (zelmeledf2)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447246376667971714/seiga-yoshika-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'cloneko (zelmeledf2)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303489570209854/maribel-renko-hug-0013.png',
).with_action(
    ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303495072874617/maribel-renko-handhold-0005.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HANDHOLD, usami_renko_id, hearn_maribel_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303502169641132/maribel-renko-hug-0012.png',
).with_action(
    ACTION_TAG_HUG, hearn_maribel_id, usami_renko_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303507785945229/maribel-renko-handhold-0004.png',
).with_action(
    ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303511892037702/maribel-renko-yukari-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HANDHOLD, yakumo_yukari_id, usami_renko_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303519450431611/maribel-renko-handhold-0002.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HANDHOLD, usami_renko_id, hearn_maribel_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303523258601514/maribel-renko-pocky-0003.png',
).with_actions(
    (ACTION_TAG_POCKY, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_POCKY, usami_renko_id, hearn_maribel_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303529965424660/maribel-renko-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HANDHOLD, usami_renko_id, hearn_maribel_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303538031198321/maribel-renko-handhold-0003.png',
).with_action(
    ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303542791606384/maribel-renko-hug-0014.png',
).with_action(
    ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303551255838935/maribel-renko-hug-0011.png',
).with_action(
    ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303555080917083/matibel-renko-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_HANDHOLD, usami_renko_id, hearn_maribel_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507459966225874965/maribel-renko-eat-0000.png',
).with_actions(
    (ACTION_TAG_EAT, hearn_maribel_id, hearn_maribel_id),
    (ACTION_TAG_EAT, usami_renko_id, usami_renko_id),
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447303580762640576/maribel-renko-hug-0015.png',
).with_action(
    ACTION_TAG_HUG, usami_renko_id, hearn_maribel_id,
).with_creator(
    'unagi sango',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310699234590770/miko-cry-0000.png',
).with_action(
    ACTION_TAG_CRY, toyosatomimi_no_miko_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310703089291396/futo-tojiko-happy-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, mononobe_no_futo_id, 0),
    (ACTION_TAG_HAPPY, soga_no_tojiko_id, 0),
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310708516585513/doremy-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310711943594195/okina-yukari-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, matara_okina_id, yakumo_yukari_id,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310723632857249/kagerou-reisen-mokou-hug-peg-0000.png',
).with_actions(
    (ACTION_TAG_HUG, imaizumi_kagerou_id, fujiwara_no_mokou_id),
    (ACTION_TAG_HUG, inaba_udongein_reisen_id, fujiwara_no_mokou_id),
    (ACTION_TAG_PEG, imaizumi_kagerou_id, fujiwara_no_mokou_id),
    (ACTION_TAG_PEG, inaba_udongein_reisen_id, fujiwara_no_mokou_id),
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310727248351503/shion-tenshi-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, yorigami_shion_id, hinanawi_tenshi_id,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310730549526538/futo-tojiko-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, soga_no_tojiko_id, mononobe_no_futo_id,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310733825019954/doremy-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310737197498428/tewi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, inaba_tewi_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310739667812444/mamizou-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, futatsuiwa_mamizou_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310743782555771/okina-yukari-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, matara_okina_id, yakumo_yukari_id,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310752489803958/seiga-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, kaku_seiga_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310755329478717/reisen-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310758617550921/murasa-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, murasa_minamitsu_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310760739995860/kagerou-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310763785060462/mokou-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, fujiwara_no_mokou_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310766909816832/kagerou-sekibanki-kiss-0001.png',
).with_actions(
    (ACTION_TAG_KISS, imaizumi_kagerou_id, sekibanki_id),
    (ACTION_TAG_KISS, sekibanki_id, imaizumi_kagerou_id),
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447310769447370985/hecatia-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, lapislazuli_hecatia_id, 0,
).with_creator(
    'kuroba rapid',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503765400977448/flandre-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, scarlet_flandre_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503770165444608/letty-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, letty_whiterock_id, 0),
    (ACTION_TAG_STARE, letty_whiterock_id, 0),
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503773525082214/orin-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kaenbyou_rin_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503777371390034/hina-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kagiyama_hina_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503782685446144/flandre-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, scarlet_flandre_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503788033441933/koishi-happy-stare-0002.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503793611604012/mokou-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, fujiwara_no_mokou_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503797365637191/koishi-happy-0004.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503801513808034/letty-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, letty_whiterock_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503805762506772/eirin-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, yagokoro_eirin_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503808459702406/minoriko-shizuha-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, aki_shizuha_id, aki_minoriko_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503812230385715/koishi-stare-0023.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503817766600755/iku-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, nagae_iku_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503822070223009/orin-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, kaenbyou_rin_id, 0),
    (ACTION_TAG_STARE, kaenbyou_rin_id, 0),
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503826184568894/minoriko-shizuha-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, aki_minoriko_id, aki_shizuha_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503831754739732/seiga-yoshika-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503835516899399/doremy-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, doremy_sweet_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503839732437043/koishi-satori-hug-0015.png',
).with_action(
    ACTION_TAG_HUG, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503843481878650/seiga-yoshika-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503846749503588/satori-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503850239033374/yuyuko-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503856224305254/parsee-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503862066843648/hecatia-junko-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, lapislazuli_hecatia_id, junko_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503866164809861/koishi-happy-0006.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503870178623530/wakasagihime-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, wakasagihime_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503875849322566/patchouli-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, patchouli_knowledge_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503878923878530/koishi-happy-stare-0001.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503888830824499/suika-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, ibuki_suika_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503892932988938/koishi-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503899459326035/flandre-marisa-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, kirisame_marisa_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503903741444190/letty-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, letty_whiterock_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503908191862804/koishi-happy-0003.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503911677067346/yukari-yuyuko-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, yakumo_yukari_id, saigyouji_yuyuko_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503916236279878/koishi-happy-0005.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503920992878652/orin-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, kaenbyou_rin_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503923945537606/minoriko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, aki_minoriko_id, 0,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447503931319255110/letty-lily_white-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, lily_white_id, letty_whiterock_id,
).with_creator(
    'iroyopon',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447681229230178335/youmu-yuyuko-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675783916028147/lily_black-lily_white-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, lily_white_id, lily_black_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675786827141272/alice-patchouli-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, patchouli_knowledge_id, margatroid_alice_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675791117648023/yukari-yuyuko-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, yakumo_yukari_id, saigyouji_yuyuko_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675795484184646/maribel-renko-kiss-0004.png',
).with_action(
    ACTION_TAG_KISS, hearn_maribel_id, usami_renko_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675803650494625/reisen-stare-wink-0000.png',
).with_actions(
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, 0),
    (ACTION_TAG_WINK, inaba_udongein_reisen_id, 0),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675807379099808/chen-nazrin-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, chen_id, nazrin_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675810453651586/okuu-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, reiuji_utsuho_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675817391030464/lunasa-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, prismriver_lunasa_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675822663012435/alice-shinki-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, shinki_id, margatroid_alice_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675840237273188/wriggle-yuuka-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, wriggle_nightbug_id, kazami_yuuka_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675844729503795/iku-mamizou-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, futatsuiwa_mamizou_id, nagae_iku_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675849267613786/akyuu-kosuzu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, motoori_kosuzu_id, hieda_no_akyuu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675858360864858/satori-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_satori_id, 0),
    (ACTION_TAG_STARE, komeiji_satori_id, 0),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675867890192619/kasen-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, ibaraki_kasen_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675876933369887/hatate-momiji-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, himekaidou_hatate_id, inubashiri_momiji_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675881966403736/marisa-youmu-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, kirisame_marisa_id, konpaku_youmu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675888060600381/wriggle-yuuka-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, wriggle_nightbug_id, kazami_yuuka_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675893010137383/reimu-marisa-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hakurei_reimu_id, kirisame_marisa_id),
    (ACTION_TAG_HANDHOLD, kirisame_marisa_id, hakurei_reimu_id),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675895170072728/kaguya-mokou-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, houraisan_kaguya_id, fujiwara_no_mokou_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675899121238057/chiruno-yukari-cosplay-handhold-0000.png',
).with_actions(
    (ACTION_TAG_COSPLAY, yakumo_yukari_id, chiruno_id),
    (ACTION_TAG_HANDHOLD, chiruno_id, yakumo_yukari_id),
    (ACTION_TAG_HANDHOLD, yakumo_yukari_id, chiruno_id),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675904217317507/byakuren-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hijiri_byakuren_id, konpaku_youmu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675909439098933/aya-hatate-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, himekaidou_hatate_id, shameimaru_aya_id),
    (ACTION_TAG_HANDHOLD, shameimaru_aya_id, himekaidou_hatate_id),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675913818079306/koishi-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, komeiji_koishi_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1511318847196627034/chen-nazrin-fluff-nom-0000.png',
).with_action(
    ACTION_TAG_FLUFF, chen_id, nazrin_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675928292360365/flandre-stare-0023.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675932474216468/aya-tewi-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, shameimaru_aya_id, inaba_tewi_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675937507377222/letty-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, letty_whiterock_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675941730910338/chiruno-letty-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, letty_whiterock_id, chiruno_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675949297438800/reimu-sanae-kiss-0006.png',
).with_action(
    ACTION_TAG_KISS, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675953122902048/reimu-sanae-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675956323156028/koakuma-patchouli-kiss-0000.png',
).with_actions(
    (ACTION_TAG_KISS, koakuma_id, patchouli_knowledge_id),
    (ACTION_TAG_KISS, patchouli_knowledge_id, koakuma_id),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675966632497252/reimu-marisa-sanae-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, kirisame_marisa_id, hakurei_reimu_id,
).with_character(
    kochiya_sanae_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675970189393940/eirin-reisen-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, inaba_udongein_reisen_id, yagokoro_eirin_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675975415627866/keine-mokou-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675983938453595/eirin-yuyuko-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, saigyouji_yuyuko_id, yagokoro_eirin_id),
    (ACTION_TAG_HANDHOLD, yagokoro_eirin_id, saigyouji_yuyuko_id),
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675988455456899/aya-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675992532455629/lily-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, lily_white_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447675998219931678/lunasa-youmu-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, prismriver_lunasa_id, konpaku_youmu_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447676005723541707/remilia-satori-kiss-0002.png',
).with_action(
    ACTION_TAG_KISS, scarlet_remilia_id, komeiji_satori_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447676011775922197/ran-shou-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, toramaru_shou_id, yakumo_ran_id,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447676016280604827/satori-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'yohane',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684173686112473/marisa-meiling-patchouli-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, patchouli_knowledge_id, hong_meiling_id,
).with_character(
    kirisame_marisa_id,
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684178551247049/hatate-kogasa-nue-sanae-handhold-hug-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, tatara_kogasa_id, kochiya_sanae_id),
    (ACTION_TAG_HANDHOLD, kochiya_sanae_id, tatara_kogasa_id),
    (ACTION_TAG_HANDHOLD, himekaidou_hatate_id, kochiya_sanae_id),
    (ACTION_TAG_HANDHOLD, kochiya_sanae_id, himekaidou_hatate_id),
    (ACTION_TAG_HUG, houjuu_nue_id, kochiya_sanae_id),
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684185954455583/aya-hatate-okuu-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, himekaidou_hatate_id, shameimaru_aya_id),
    (ACTION_TAG_HANDHOLD, shameimaru_aya_id, himekaidou_hatate_id),
    (ACTION_TAG_HANDHOLD, himekaidou_hatate_id, reiuji_utsuho_id),
    (ACTION_TAG_HANDHOLD, reiuji_utsuho_id, himekaidou_hatate_id),
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684189020229732/koishi-okuu-orin-satori-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, komeiji_koishi_id, reiuji_utsuho_id,
).with_characters(
    kaenbyou_rin_id,
    komeiji_satori_id,
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684192719732878/tenshi-yukari-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, hinanawi_tenshi_id, yakumo_yukari_id,
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684197098586273/reimu-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684201141895198/reimu-sanae-kiss-0007.png',
).with_actions(
    (ACTION_TAG_KISS, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_KISS, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447684205394792650/reimu-sanae-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hakurei_reimu_id, kochiya_sanae_id),
    (ACTION_TAG_HANDHOLD, kochiya_sanae_id, hakurei_reimu_id),
).with_creator(
    'suzushiro yukari',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689896520187904/orin-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689902568374364/koishi-stare-0024.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689906666213376/yuuka-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689909748891749/suwako-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, moriya_suwako_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689913750388736/lily-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, lily_white_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689918846341223/koishi-happy-stare-0003.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689924156461228/flandre-stare-0024.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689927990186024/byakuren-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, hijiri_byakuren_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689932754911423/mokou-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689938186539008/koishi-happy-stare-0004.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689941449707583/wakasagihime-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, wakasagihime_id, 0),
    (ACTION_TAG_STARE, wakasagihime_id, 0),
).with_creator(
    'isa',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447689944381263942/mokou-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'isa',
)


TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694702462898377/reisen-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694706611064962/suwako-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, moriya_suwako_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694711165816862/yuuka-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694715599458424/reisen-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, inaba_udongein_reisen_id, 0),
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, 0),
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694719369875688/youmu-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694722360672288/tewi-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, inaba_tewi_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694725783224320/koakuma-patchouli-hug-peg-0000.png',
).with_actions(
    (ACTION_TAG_HUG, patchouli_knowledge_id, koakuma_id),
    (ACTION_TAG_PEG, patchouli_knowledge_id, koakuma_id),
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694728534556773/reisen-happy-stare-0001.png',
).with_actions(
    (ACTION_TAG_HAPPY, inaba_udongein_reisen_id, 0),
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, 0),
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694733832093717/reisen-tewi-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, inaba_tewi_id, 0),
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, 0),
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694739099881564/chen-orin-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, chen_id, kaenbyou_rin_id,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694742547861615/koakuma-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, koakuma_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694747300008088/reisen-tewi-peg-stare-0000.png',
).with_actions(
    (ACTION_TAG_PEG, inaba_udongein_reisen_id, inaba_tewi_id),
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, inaba_tewi_id),
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694751448039606/reisen-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447694761291943986/aya-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'unowen',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447698340950310975/reisen-tewi-carry-0003.png',
).with_action(
    ACTION_TAG_CARRY, inaba_udongein_reisen_id, inaba_tewi_id,
).with_creator(
    'fuantei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447698344624390235/shinky-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, shinki_id, 0,
).with_creator(
    'fuantei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447698347476386043/shinky-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, shinki_id, 0,
).with_creator(
    'fuantei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447698351528083456/hijiri-miko-handhold-stare-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hijiri_byakuren_id, toyosatomimi_no_miko_id),
    (ACTION_TAG_STARE, hijiri_byakuren_id, toyosatomimi_no_miko_id),
).with_creator(
    'fuantei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447698356255068452/kokoro-dance-0000.png',
).with_action(
    ACTION_TAG_DANCE, hata_no_kokoro_id, 0,
).with_creator(
    'fuantei',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705712557031647/marisa-reimu-kiss-0014.png',
).with_action(
    ACTION_TAG_KISS, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705716986216550/toyohime-yorihime-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, watatsuki_no_toyohime_id, watatsuki_no_yorihime_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507456970519609385/nue-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, houjuu_nue_id, houjuu_nue_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705726733779076/kogasa-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, tatara_kogasa_id, 0,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705729137119423/maribel-renko-kiss-0005.png',
).with_actions(
    (ACTION_TAG_KISS, hearn_maribel_id, usami_renko_id),
    (ACTION_TAG_KISS, usami_renko_id, hearn_maribel_id),
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705732563603668/reimu-suika-cosplay-0000.png',
).with_action(
    ACTION_TAG_COSPLAY, ibuki_suika_id, hakurei_reimu_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705736359706886/marisa-reimu-pocky-0008.png',
).with_action(
    ACTION_TAG_POCKY, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705739425480765/marisa-reimu-hug-0007.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705743150022907/marisa-reimu-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705746908250272/hina-patchouli-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kagiyama_hina_id, patchouli_knowledge_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705756110553231/alice-shinki-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, shinki_id, margatroid_alice_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705759407280219/marisa-reimu-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, hakurei_reimu_id, kirisame_marisa_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705763064709201/minoriko-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, aki_minoriko_id, 0,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705765677895842/hatate-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, himekaidou_hatate_id, 0,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705775064748203/alice-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, margatroid_alice_id, 0,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705780144046311/flandre-remilia-hug-0009.png',
).with_action(
    ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507461908079448115/mironiko-shizuha-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, aki_shizuha_id, aki_shizuha_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705791326064864/marisa-reimu-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447705795763507251/akyuu-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, hieda_no_akyuu_id, 0,
).with_creator(
    'kanoe soushi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447709191702581448/aya-momiji-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'minagi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447709194852503745/marisa-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, kirisame_marisa_id, 0,
).with_creator(
    'minagi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447709197885116536/reisen-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'minagi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720466646044682/seiga-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kaku_seiga_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720469338919124/wriggle-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, wriggle_nightbug_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720472564203632/reimu-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, hakurei_reimu_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720477178200166/hina-dance-0000.png',
).with_action(
    ACTION_TAG_DANCE, kagiyama_hina_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720480294305802/murasa-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, murasa_minamitsu_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720483607806104/reimu-yukari-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, hakurei_reimu_id, yakumo_yukari_id,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720485596168262/murasa-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, murasa_minamitsu_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720489337491597/wakasagihime-happy-stare-0001.png',
).with_actions(
    (ACTION_TAG_HAPPY, wakasagihime_id, 0),
    (ACTION_TAG_STARE, wakasagihime_id, 0),
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720491635834930/kaguya-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, houraisan_kaguya_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720493871530237/murasa-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, murasa_minamitsu_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720497260527806/byakuren-lap_sleep-0000.png',
).with_action(
    ACTION_TAG_LAP_SLEEP, 0, hijiri_byakuren_id,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720500959903764/kogasa-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720504424267978/sagume-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720507503018054/orin-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720511210524763/kanako-blush-stare-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, yasaka_kanako_id, 0),
    (ACTION_TAG_STARE, yasaka_kanako_id, 0),
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720515358818364/alice-marisa-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, kirisame_marisa_id, 0),
    (ACTION_TAG_STARE, margatroid_alice_id, 0),
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720519939133470/yuuka-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720525316231208/tojiko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, soga_no_tojiko_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720530328420525/akyuu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, hieda_no_akyuu_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720534711205952/renko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, usami_renko_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720537978568734/keine-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720541476753458/yuuka-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507459828996505720/nitori-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, kawashiro_nitori_id, kawashiro_nitori_id,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720548930162689/ran-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, yakumo_ran_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720551815577600/koishi-stare-0025.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720557947785246/kyouko-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kasodani_kyouko_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720562989469737/komachi-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, onozuka_komachi_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720565313114183/kosuzu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, motoori_kosuzu_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720570589548629/patchouli-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, patchouli_knowledge_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720574611619871/marisa-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720578755858495/keine-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720583444828180/remilia-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, scarlet_remilia_id, 0),
    (ACTION_TAG_STARE, scarlet_remilia_id, 0),
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720586498539752/akyuu-kosuzu-moon-0000.png',
).with_actions(
    (ACTION_TAG_MOON, hieda_no_akyuu_id, 0),
    (ACTION_TAG_MOON, motoori_kosuzu_id, 0),
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720592122970252/yuuka-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447720594782031957/hina-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'ginji (sakaki summer_id)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726732504338493/keine-mokou-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, kamishirasawa_keine_id, fujiwara_no_mokou_id,
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726736014835944/mokou-reisen-cosplay-0000.png',
).with_action(
    ACTION_TAG_COSPLAY, fujiwara_no_mokou_id, inaba_udongein_reisen_id,
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726742797287524/mokou-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726746274365471/yukari-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, yakumo_yukari_id, 0,
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726749990522900/sanae-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, 0,
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726754360856596/reimu-yuuka-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hakurei_reimu_id, kazami_yuuka_id),
    (ACTION_TAG_HANDHOLD, kazami_yuuka_id, hakurei_reimu_id),
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726760262369401/mokou-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'tori rui',
).with_editor(
    'HuyaneMatsu'
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447726764783702036/yuuka-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'tori rui',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447728817115234354/satori-yukari-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, yakumo_yukari_id, komeiji_satori_id,
).with_creator(
    'kurokuro',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872804564500600/luna-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, luna_child_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507458795423400056/sunny-eat-happy-0000.png',
).with_actions(
    (ACTION_TAG_EAT, sunny_milk_id, 0),
    (ACTION_TAG_HAPPY, sunny_milk_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872812458049546/orin-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872816799285298/yuuka-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872821832187974/luna-star-sunny-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, sunny_milk_id, luna_child_id),
    (ACTION_TAG_HANDHOLD, sunny_milk_id, star_sapphire_id),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872824982372493/hatate-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, himekaidou_hatate_id, 0),
    (ACTION_TAG_STARE, himekaidou_hatate_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872829017161829/orin-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872833572311142/kogasa-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, tatara_kogasa_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872838836031632/shizuha-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, aki_shizuha_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872842191339623/orin-momiji-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, kaenbyou_rin_id, inubashiri_momiji_id,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872847795064906/nazrin-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, nazrin_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872853612560525/minoriko-shizuha-hug-0002.png',
).with_action(
    ACTION_TAG_HUG, aki_shizuha_id, aki_minoriko_id,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872858314510336/eirin-kaguya-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, houraisan_kaguya_id, 0),
    (ACTION_TAG_STARE, yagokoro_eirin_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872861128888321/kanako-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, yasaka_kanako_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872865033654464/kogasa-wink-0001.png',
).with_action(
    ACTION_TAG_WINK, tatara_kogasa_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872870427660348/alice-murder-0001.png',
).with_action(
    ACTION_TAG_MURDER, margatroid_alice_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872872805695553/chiruno-letty-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, chiruno_id, 0),
    (ACTION_TAG_STARE, letty_whiterock_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872877100662825/kogasa-wink-0002.png',
).with_action(
    ACTION_TAG_WINK, tatara_kogasa_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872880254648431/akyuu-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, hieda_no_akyuu_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872884813861007/suwako-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, moriya_suwako_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872889821859943/orin-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872892535705600/mokou-moon-stare-0000.png',
).with_actions(
    (ACTION_TAG_MOON, fujiwara_no_mokou_id, 0),
    (ACTION_TAG_STARE, fujiwara_no_mokou_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872896247529585/yuuka-wriggle-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kazami_yuuka_id, 0,
).with_character(
    wriggle_nightbug_id,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872899636531241/dai-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, daiyousei_id, 0),
    (ACTION_TAG_STARE, daiyousei_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872903583371416/nue-stare-0066.png',
).with_action(
    ACTION_TAG_STARE, houjuu_nue_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872908897550467/kogasa-sanae-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kochiya_sanae_id, tatara_kogasa_id,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872913612210237/aya-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872916728582237/rumia-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, rumia_id, 0),
    (ACTION_TAG_STARE, rumia_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872921237458955/orin-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872926467489922/medi-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, medicine_melancholy_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872933073784892/murasa-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, murasa_minamitsu_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872937700098178/akyuu-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, hieda_no_akyuu_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872941470646343/okuu-orin-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, kaenbyou_rin_id, 0),
    (ACTION_TAG_STARE, reiuji_utsuho_id, 0),
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447872945912283252/yamame-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kurodani_yamame_id, 0,
).with_creator(
    'sui. (ayase)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447883859252350986/mystia-tokiko-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, tokiko_id, lorelei_mystia_id,
).with_creator(
    'oka (bananashoe)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447883863249522698/chiruno-dai-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, daiyousei_id, chiruno_id,
).with_creator(
    'oka (bananashoe)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906810622120018/youmu-happy-0003.png',
).with_action(
    ACTION_TAG_HAPPY, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906817303642246/youmu-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906824908050474/reimu-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906831623262319/youmu-murder-0005.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906838694592573/youmu-moon-0001.png',
).with_action(
    ACTION_TAG_MOON, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906844554297384/youmu-happy-stare-0004.png',
).with_actions(
    (ACTION_TAG_HAPPY, konpaku_youmu_id, 0),
    (ACTION_TAG_STARE, konpaku_youmu_id, 0),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906849801240667/marisa-youmu-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kirisame_marisa_id, konpaku_youmu_id),
    (ACTION_TAG_HANDHOLD, konpaku_youmu_id, kirisame_marisa_id),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906857396994058/reisen-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906867459133511/youmu-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906872043503749/youmu-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906877437382739/reimu-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906883489763368/youmu-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906893480722462/youmu-wink-0001.png',
).with_action(
    ACTION_TAG_WINK, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906901731049504/youmu-murder-0003.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906908290809907/youmu-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906912497696900/marisa-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kirisame_marisa_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906920164888798/youmu-murder-0004.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906926561198183/youmu-happy-stare-0003.png',
).with_actions(
    (ACTION_TAG_HAPPY, konpaku_youmu_id, 0),
    (ACTION_TAG_STARE, konpaku_youmu_id, 0),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906933406437416/youmu-happy-stare-0001.png',
).with_actions(
    (ACTION_TAG_HAPPY, konpaku_youmu_id, 0),
    (ACTION_TAG_STARE, konpaku_youmu_id, 0),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906937202151504/youmu-yuyuko-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906943829016676/youmu-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447908788429394081/reisen-sanae-youmu-hug-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kochiya_sanae_id, konpaku_youmu_id),
    (ACTION_TAG_HUG, inaba_udongein_reisen_id, konpaku_youmu_id),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906956391219251/youmu-murder-0002.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906962996990083/youmu-happy-stare-0002.png',
).with_actions(
    (ACTION_TAG_HAPPY, konpaku_youmu_id, 0),
    (ACTION_TAG_STARE, konpaku_youmu_id, 0),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906970983075934/youmu-murder-0001.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906974875385877/youmu-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507457482769961040/youmu-eat-0002.png',
).with_action(
    ACTION_TAG_EAT, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507458211379154984/youmu-eat-0003.png',
).with_action(
    ACTION_TAG_EAT, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906993846095883/flandre-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447906999991013417/youmu-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907003644252245/koishi-stare-0026.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907010577436755/youmu-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907016801652747/yuyuko-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, saigyouji_yuyuko_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507457307678871673/youmu-eat-0001.png',
).with_action(
    ACTION_TAG_EAT, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907028415807499/lunasa-youmu-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, prismriver_lunasa_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907036473069669/youmu-kiss-0000.gif',
).with_action(
    ACTION_TAG_KISS, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907042588364850/youmu-yuyuko-handhold-hug-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, saigyouji_yuyuko_id, konpaku_youmu_id),
    (ACTION_TAG_HUG, saigyouji_yuyuko_id, konpaku_youmu_id),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907047373930559/alice-marisa-handhold-0002.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_HANDHOLD, margatroid_alice_id, kirisame_marisa_id),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907051392208978/yuyuko-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907056639021138/yooumu-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907061437300828/youmu-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907067003146242/marisa-youmu-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, kirisame_marisa_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907073479413815/youmu-rawr-0000.png',
).with_action(
    ACTION_TAG_RAWR, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907080697544876/youmu-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907088327118848/marisa-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, kirisame_marisa_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907093003632740/youmu-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907098125140121/youmu-yuyuko-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907103003115551/sanae-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kochiya_sanae_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907106475999304/youmu-happy-0004.png',
).with_action(
    ACTION_TAG_HAPPY, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907113455194193/youmu-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, konpaku_youmu_id, 0),
    (ACTION_TAG_STARE, konpaku_youmu_id, 0),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907118618513489/yuyuko-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907123022397532/youmu-happy-0005.png',
).with_action(
    ACTION_TAG_HAPPY, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907128579981483/youmu-handhold-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, konpaku_youmu_id, konpaku_youmu_id),
    (ACTION_TAG_KISS, konpaku_youmu_id, konpaku_youmu_id),
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907135722623068/sakuya-youmu-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907140080635974/youmu-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907144778383441/youmu-hug-0001.png',
).with_action(
    ACTION_TAG_HUG, konpaku_youmu_id, konpaku_youmu_id,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907148989333696/youmu-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1447907152076476448/youmu-murder-0006.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720702528655400/orin-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, kaenbyou_rin_id, 0,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720705901002763/youmu-yuyuko-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720708950134977/suika-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, ibuki_suika_id, 0,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720713245229077/hina-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720716353208421/ran-reimu-yukari-peg-0000.png',
).with_action(
    ACTION_TAG_PEG, yakumo_yukari_id, hakurei_reimu_id,
).with_character(
    yakumo_ran_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720719628959774/chen-ran-yukari-hug-0002.png',
).with_actions(
    (ACTION_TAG_HUG, yakumo_yukari_id, yakumo_ran_id),
    (ACTION_TAG_HUG, yakumo_ran_id, chen_id),
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720722640601209/satori-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, komeiji_satori_id, 0,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720725953974393/youmu-yuyuko-pat-0002.png',
).with_action(
    ACTION_TAG_PAT, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720729896616068/alice-marisa-kiss-0006.png',
).with_actions(
    (ACTION_TAG_KISS, margatroid_alice_id, kirisame_marisa_id),
    (ACTION_TAG_KISS, kirisame_marisa_id, margatroid_alice_id),
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720732379516928/kanako-suwako-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, yasaka_kanako_id, moriya_suwako_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720734963204228/reimu-stare-0019.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720737819525233/reimu-remilia-bite-0000.png',
).with_action(
    ACTION_TAG_BITE, scarlet_remilia_id, hakurei_reimu_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720741816963163/sanae-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, kochiya_sanae_id, 0,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720745629454518/koishi-happy-stare-0027.png',
).with_actions(
    (ACTION_TAG_HAPPY, komeiji_koishi_id, 0),
    (ACTION_TAG_STARE, komeiji_koishi_id, 0),
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720748535976007/reimu-yukari-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, hakurei_reimu_id, yakumo_yukari_id),
    (ACTION_TAG_HANDHOLD, yakumo_yukari_id, hakurei_reimu_id),
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720750683717704/alice-marisa-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, margatroid_alice_id, kirisame_marisa_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1449720756412874853/reisen-tewi-hug-0003.png',
).with_action(
    ACTION_TAG_HUG, inaba_udongein_reisen_id, inaba_tewi_id,
).with_creator(
    'harano',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401914902380564/rumia-wantsu-0000.png',
).with_action(
    ACTION_TAG_WANTSU, rumia_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401920984387705/sekibanki-blush-0001.png',
).with_action(
    ACTION_TAG_BLUSH, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401926281527316/sekibanki-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401929096167577/sekibanki-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401932828971139/rumia-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, rumia_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401935605600347/sekibanki-eat-stare-0001.png',
).with_actions(
    (ACTION_TAG_EAT, sekibanki_id, 0),
    (ACTION_TAG_STARE, sekibanki_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401939670007829/kagerou-sekibanki-stare-fluff-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, sekibanki_id, imaizumi_kagerou_id),
    (ACTION_TAG_STARE, sekibanki_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401943461400646/sekibanki-eat-stare-0000.png',
).with_actions(
    (ACTION_TAG_EAT, sekibanki_id, 0),
    (ACTION_TAG_STARE, sekibanki_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401947651641355/doremy-sagume-push_down-0000.png',
).with_action(
    ACTION_TAG_PUSH_DOWN, kishin_sagume_id, doremy_sweet_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401951199887390/orin-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, kaenbyou_rin_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507445667545743440/reisen-tewi-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, inaba_tewi_id, inaba_udongein_reisen_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507442668681298031/kokoro-ichirin-murasa-nue-unzan-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, murasa_minamitsu_id, houjuu_nue_id,
).with_characters(
    kumoi_ichirin_id,
    hata_no_kokoro_id,
    unzan_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401962428305610/sunny-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, sunny_milk_id, 0),
    (ACTION_TAG_STARE, sunny_milk_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401964751818873/sekibanki-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401970317791323/sekibanki-pyon-0000.png',
).with_action(
    ACTION_TAG_PYON, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401983558942740/suika-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, ibuki_suika_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401987182952670/parsee-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, mizuhashi_parsee_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401990471417926/sekibanki-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401993491189760/luna-happy-stare-0001.png',
).with_actions(
    (ACTION_TAG_HAPPY, luna_child_id, 0),
    (ACTION_TAG_STARE, luna_child_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507401998012776528/sekibanki-blush-0002.png',
).with_action(
    ACTION_TAG_BLUSH, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402002798481408/meiling-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, hong_meiling_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402006120108263/sagzme-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402009693655111/sanae-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, kochiya_sanae_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402013137436702/kagerou-rawr-0000.png',
).with_action(
    ACTION_TAG_RAWR, imaizumi_kagerou_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402016241221714/aya-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, shameimaru_aya_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402019273703464/sekibanki-moon-0002.png',
).with_action(
    ACTION_TAG_MOON, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402022054531212/renko-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, usami_renko_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402025992982588/sekibanki-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402030162120834/sekibanki-cook-0000.png',
).with_action(
    ACTION_TAG_COOK, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507476296274415777/eika-urumi-cry-cry_on-0000.png',
).with_actions(
    (ACTION_TAG_CRY, ebisu_eika_id, 0),
    (ACTION_TAG_CRY_ON, ebisu_eika_id, ushizaki_urumi_id),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402037439238215/sekibanki-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402041830539424/kogasa-bully-sekibanki-0000.png',
).with_action(
    ACTION_TAG_BULLY, tatara_kogasa_id, sekibanki_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402045311811776/sekibanki-happy-0005.png',
).with_action(
    ACTION_TAG_HAPPY, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402049485279353/remilia-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402054182637739/joon-shion-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, yorigami_shion_id, yorigami_joon_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402058939240610/kogasa-stare-0019.png',
).with_action(
    ACTION_TAG_STARE, tatara_kogasa_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402062382764223/star-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, star_sapphire_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402067671650304/youmu-murder-0008.png',
).with_action(
    ACTION_TAG_MURDER, konpaku_youmu_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402072926982184/sekibanki-moon-0001.png',
).with_action(
    ACTION_TAG_MOON, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508060889272680488/sekibanki-wakasagihime-fish-0000.gif',
).with_action(
    ACTION_TAG_FISH, sekibanki_id, wakasagihime_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402080455884982/wakasagihime-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, wakasagihime_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402084071379107/doremy-sumireko-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, doremy_sweet_id, usami_sumireko_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402087812825228/youmu-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, konpaku_youmu_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402097140826142/reisen-happy-stare-0002.png',
).with_actions(
    (ACTION_TAG_HAPPY, inaba_udongein_reisen_id, 0),
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402100550799370/sekibanki-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402102912323716/chiruno-angry-0000.png',
).with_action(
    ACTION_TAG_ANGRY, chiruno_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402106791792810/suika-rawr-0000.png',
).with_action(
    ACTION_TAG_RAWR, ibuki_suika_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402110625386496/flandre-yuuma-feed-0003.png',
).with_action(
    ACTION_TAG_FEED, scarlet_flandre_id, toutetsu_yuuma_id,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402114564100136/sekibanki-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, sekibanki_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402118783565885/takane-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, yamashiro_takane_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402122017378345/tsukasa-kon-0040.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402126521798800/kagerou-sekibanki-carry-wave-0000.png',
).with_actions(
    (ACTION_TAG_CARRY, imaizumi_kagerou_id, sekibanki_id),
    (ACTION_TAG_WAVE, imaizumi_kagerou_id, 0),
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507402130892525640/yuugi-drink-0000.png',
).with_action(
    ACTION_TAG_DRINK, hoshiguma_yuugi_id, 0,
).with_creator(
    'isu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507491080856404078/youmu-pyon-0000.png',
).with_action(
    ACTION_TAG_PYON, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507491085835042846/youmu-pyon-0001.png',
).with_action(
    ACTION_TAG_PYON, konpaku_youmu_id, 0,
).with_creator(
    'Sazanami Mio',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852096844595360/sakuya-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, izayoi_sakuya_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852102737858641/flandre-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, scarlet_flandre_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852110014971954/remilia-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852117996605540/koishi-satori-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_character(
    komeiji_satori_id,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852125433237585/koishi-stare-0027.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852132940906777/remilia-stare-0012.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852137726476429/remilia-smug-0000.png',
).with_action(
    ACTION_TAG_SMUG, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852144630562978/marisa-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, kirisame_marisa_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852153111445654/remilia-stare-0014.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852160593825892/parsee-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852170660286505/reimu-stare-0020.png',
).with_action(
    ACTION_TAG_STARE, hakurei_reimu_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852177383882762/remilia-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852181460746411/remilia-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852189845028915/flandre-remilia-poke-0000.png',
).with_action(
    ACTION_TAG_POKE, scarlet_remilia_id, scarlet_flandre_id,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852200477458614/remilia-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852208337846332/sakuya-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, izayoi_sakuya_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852216512282815/flandre-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, scarlet_flandre_id, 0),
    (ACTION_TAG_STARE, scarlet_flandre_id, 0),
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852222724177990/flandre-remilia-hug-sleepy-0000.png',
).with_actions(
    (ACTION_TAG_HUG, scarlet_flandre_id, scarlet_remilia_id),
    (ACTION_TAG_HUG, scarlet_remilia_id, 0),
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852228940267691/flandre-remilia-bite-0000.png',
).with_action(
    ACTION_TAG_BITE, scarlet_flandre_id, scarlet_remilia_id,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852233562263682/youmu-murder-stare-0000.png',
).with_actions(
    (ACTION_TAG_MURDER, konpaku_youmu_id, 0),
    (ACTION_TAG_STARE, konpaku_youmu_id, 0),
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852236829753506/remilia-hungry-0000.png',
).with_action(
    ACTION_TAG_HUNGRY, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852240357167295/remilia-sakuya-hungry-0000.png',
).with_action(
    ACTION_TAG_HUNGRY, scarlet_remilia_id, 0,
).with_character(
    izayoi_sakuya_id,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852244731695234/remilia-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852251803160597/remilia-sleepy-0000.png',
).with_action(
    ACTION_TAG_SLEEPY, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852260254941367/remilia-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852268446155004/remilia-smug-stare-0000.png',
).with_actions(
    (ACTION_TAG_SMUG, scarlet_remilia_id, 0),
    (ACTION_TAG_STARE, scarlet_remilia_id, 0),
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1507852276239437968/reisen-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'homura',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508002325979988159/koishi-happy-0007.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508002337816576060/kogasa-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, tatara_kogasa_id, 0,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508002357059911840/junko-reisen-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, junko_id, inaba_udongein_reisen_id,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508002359639543908/alice-marisa-reimu-eat-0000.png',
).with_actions(
    (ACTION_TAG_EAT, hakurei_reimu_id, 0),
    (ACTION_TAG_EAT, kirisame_marisa_id, 0),
).with_character(
    margatroid_alice_id,
).with_creator(
    'Dairi',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018929141022770/doremy-smug-stare-0000.png',
).with_actions(
    (ACTION_TAG_SMUG, doremy_sweet_id, 0),
    (ACTION_TAG_STARE, doremy_sweet_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018934773714954/flandre-crazy-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, scarlet_flandre_id, 0),
    (ACTION_TAG_CRAZY, scarlet_flandre_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018939815264297/rumia-angry-0000.png',
).with_action(
    ACTION_TAG_ANGRY, rumia_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018945045827675/rumia-crazy-0000.png',
).with_action(
    ACTION_TAG_CRAZY, rumia_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018952628867122/iku-point-0000.png',
).with_action(
    ACTION_TAG_POINT, nagae_iku_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018957263573073/rumia-hungry-0000.png',
).with_action(
    ACTION_TAG_HUNGRY, rumia_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018963571802292/okina-tmai-satono-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, matara_okina_id, 0,
).with_characters(
    nishida_satono_id,
    teireida_mai_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018966860140687/tsukasa-kon-0024.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'Kurachi Mizuki',
).with_editor(
    'Huyane Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018970504986694/kasen-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, ibaraki_kasen_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018979539652628/satori-shion-stare-0000.png',
).with_actions(
    (ACTION_TAG_STARE, komeiji_satori_id, 0),
    (ACTION_TAG_STARE, yorigami_shion_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018984295989288/tenshi-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, hinanawi_tenshi_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018986477158501/suika-drink-0000.png',
).with_action(
    ACTION_TAG_DRINK, ibuki_suika_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018990436581556/remilia-stare-0015.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508018994421174353/sagume-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, kishin_sagume_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019002801127495/ran-tsukasa-bully-0001.png',
).with_action(
    ACTION_TAG_BULLY, yakumo_ran_id, kudamaki_tsukasa_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019006723063908/shion-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, yorigami_shion_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508020917245313025/rumia-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, rumia_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019015174586388/junko-reisen-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, junko_id, inaba_udongein_reisen_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019017972060221/youmu-yuyuko-eat-0000.png',
).with_actions(
    (ACTION_TAG_EAT, konpaku_youmu_id, 0),
    (ACTION_TAG_EAT, saigyouji_yuyuko_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019021642076160/nue-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, houjuu_nue_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019025978851328/junko-reisen-nom-stare-0000.png',
).with_actions(
    (ACTION_TAG_NOM, junko_id, inaba_udongein_reisen_id),
    (ACTION_TAG_STARE, junko_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019031486103593/hina-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, kagiyama_hina_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019037081436180/minoriko-shizuha-handhold-happy-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, aki_minoriko_id, aki_shizuha_id),
    (ACTION_TAG_HANDHOLD, aki_shizuha_id, aki_minoriko_id),
    (ACTION_TAG_HAPPY, aki_minoriko_id, 0),
    (ACTION_TAG_HAPPY, aki_shizuha_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019042441760869/sanae-eat-stare-0000.png',
).with_actions(
    (ACTION_TAG_EAT, kochiya_sanae_id, 0),
    (ACTION_TAG_STARE, kochiya_sanae_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019047336509470/tenshi-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, hinanawi_tenshi_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019052893835274/momiji-murder-0001.png',
).with_action(
    ACTION_TAG_MURDER, inubashiri_momiji_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019059906711572/momiji-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, inubashiri_momiji_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019065753567383/remilia-happy-stare-0001.png',
).with_actions(
    (ACTION_TAG_HAPPY, scarlet_remilia_id, 0),
    (ACTION_TAG_STARE, scarlet_remilia_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019072107806730/sekibanki-smirk-0000.png',
).with_action(
    ACTION_TAG_SMIRK, sekibanki_id, 0
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019079074549760/ran-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, yakumo_ran_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019084305109072/koakuma-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, koakuma_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019091506724914/reimu-sanae-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, kochiya_sanae_id, hakurei_reimu_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019096103424070/tewi-stare-0001.png',
).with_action(
    ACTION_TAG_STARE, inaba_tewi_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019099043893288/reimu-wakasagihime-fish-0000.png',
).with_action(
    ACTION_TAG_FISH, hakurei_reimu_id, wakasagihime_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019101589700649/rumia-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, rumia_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019108132814960/reimu-yuugi-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, hoshiguma_yuugi_id, hakurei_reimu_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019112994144336/ran-tsukasa-cosplay-kon-0002.png',
).with_actions(
    (ACTION_TAG_COSPLAY, yakumo_ran_id, kudamaki_tsukasa_id),
    (ACTION_TAG_KON, yakumo_ran_id, 0),
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019116991316029/tsukasa-kon-0025.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019122200510464/okina-smug-0000.png',
).with_action(
    ACTION_TAG_SMUG, matara_okina_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019127263170601/junko-reisen-cosplay-0000.png',
).with_action(
    ACTION_TAG_COSPLAY, junko_id, inaba_udongein_reisen_id,
).with_character(
    inaba_udongein_reisen_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019131964723200/nue-moon-0001.png',
).with_action(
    ACTION_TAG_MOON, houjuu_nue_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019136712806401/ran-tsukasa-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, yakumo_ran_id, kudamaki_tsukasa_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019142853267547/satori-blush-kyun-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, komeiji_satori_id, 0),
    (ACTION_TAG_KYUN, komeiji_satori_id, 0),
).with_characters(
    kaenbyou_rin_id,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508019146791714907/koishi-stare-0028.png',
).with_action(
    ACTION_TAG_STARE, komeiji_koishi_id, 0,
).with_creator(
    'Kurachi Mizuki',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039760315420805/aya-momiji-push_down-0000.png',
).with_action(
    ACTION_TAG_PUSH_DOWN, shameimaru_aya_id, inubashiri_momiji_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039768368480266/saki-stare-0002.png',
).with_action(
    ACTION_TAG_STARE, kurokoma_saki_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039774160814241/chiruno-wink-0001.png',
).with_action(
    ACTION_TAG_WINK, chiruno_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039780435365959/chen-ran-hug-pat-0000.png',
).with_actions(
    (ACTION_TAG_HUG, yakumo_ran_id, chen_id),
    (ACTION_TAG_PAT, yakumo_ran_id, chen_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039785313468446/kagerou-hungry-0000.png',
).with_action(
    ACTION_TAG_HUNGRY, imaizumi_kagerou_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039791252476104/kagerou-tewi-fluff-nom-0000.png',
).with_actions(
    (ACTION_TAG_FLUFF, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_NOM, imaizumi_kagerou_id, inaba_tewi_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039794796793957/ran-blush-0001.png',
).with_action(
    ACTION_TAG_BLUSH, yakumo_ran_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039807081910333/chiruno-happy-0003.png',
).with_action(
    ACTION_TAG_HAPPY, chiruno_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039815910920213/kagerou-shinki-cosplay-0000.png',
).with_actions(
    (ACTION_TAG_COSPLAY, imaizumi_kagerou_id, shinki_id),
    (ACTION_TAG_COSPLAY, shinki_id, imaizumi_kagerou_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039821178835015/hina-stare-0010.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039825280733264/kyouko-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, kasodani_kyouko_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039836257489046/koishi-sleep-0000.png',
).with_action(
    ACTION_TAG_SLEEP, komeiji_koishi_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039840845926402/momiji-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, inubashiri_momiji_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039845891805184/flandre-reimu-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, scarlet_flandre_id, hakurei_reimu_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039851759632474/wakasagihime-kyun-0000.png',
).with_action(
    ACTION_TAG_KYUN, wakasagihime_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039859439276152/kagerou-wakasagihime-handhold-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, imaizumi_kagerou_id, wakasagihime_id),
    (ACTION_TAG_HANDHOLD, wakasagihime_id, imaizumi_kagerou_id),
    (ACTION_TAG_KISS, wakasagihime_id, imaizumi_kagerou_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039868293578792/sekibanki-wave-0000.png',
).with_action(
    ACTION_TAG_WAVE, sekibanki_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039873108643971/aya-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, shameimaru_aya_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039879043321917/biten-enoko-eat-0000.png',
).with_actions(
    (ACTION_TAG_EAT, mitsugashira_enoko_id, 0),
    (ACTION_TAG_EAT, son_biten_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039885406081125/momiji-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, inubashiri_momiji_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039895166222457/kagerou-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, imaizumi_kagerou_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039901726244904/suika-happy-0002.png',
).with_action(
    ACTION_TAG_HAPPY, ibuki_suika_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039908600709250/okuu-orin-handhold-sleep-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kaenbyou_rin_id, reiuji_utsuho_id),
    (ACTION_TAG_HANDHOLD, reiuji_utsuho_id, kaenbyou_rin_id),
    (ACTION_TAG_SLEEP, kaenbyou_rin_id, 0),
    (ACTION_TAG_SLEEP, reiuji_utsuho_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039912723578990/aya-point-wink-0000.png',
).with_actions(
    (ACTION_TAG_POINT, shameimaru_aya_id, 0),
    (ACTION_TAG_WINK, shameimaru_aya_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039918020988978/flandre-stare-0025.png',
).with_action(
    ACTION_TAG_STARE, scarlet_flandre_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039920625909811/yorihime-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, watatsuki_no_yorihime_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039924052525226/kagerou-wakasagihime-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, wakasagihime_id, imaizumi_kagerou_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039927915352144/shion-feed-0000.png',
).with_action(
    ACTION_TAG_FEED, yorigami_shion_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039934999789698/yuyuko-feed-stare-0000.png',
).with_actions(
    (ACTION_TAG_FEED, saigyouji_yuyuko_id, 0),
    (ACTION_TAG_STARE, saigyouji_yuyuko_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039939298951218/kagerou-blush-0001.png',
).with_action(
    ACTION_TAG_BLUSH, imaizumi_kagerou_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039948769427606/koishi-satori-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, komeiji_koishi_id, komeiji_satori_id),
    (ACTION_TAG_HANDHOLD, komeiji_satori_id, komeiji_koishi_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039954742247434/shinmyoumaru-wakasagihime-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, wakasagihime_id, sukuna_shinmyoumaru_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039959137878147/kagerou-stare-0006.png',
).with_action(
    ACTION_TAG_STARE, imaizumi_kagerou_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039965005840466/wakasagihime-blush-stare-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, wakasagihime_id, 0),
    (ACTION_TAG_STARE, wakasagihime_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039970584002661/ran-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, yakumo_ran_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039978884661288/flandre-koishi-push_down-0000.png',
).with_action(
    ACTION_TAG_PUSH_DOWN, scarlet_flandre_id, komeiji_koishi_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039985637621831/chen-ran-yukari-pat-0000.png',
).with_action(
    ACTION_TAG_PAT, yakumo_yukari_id, chen_id,
).with_character(
    yakumo_ran_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039991505321984/ran-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, yakumo_ran_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508039995158696037/momiji-cook-0000.png',
).with_action(
    ACTION_TAG_COOK, inubashiri_momiji_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040000418349096/sanae-kyun-wink-0000.png',
).with_actions(
    (ACTION_TAG_KYUN, kochiya_sanae_id, 0),
    (ACTION_TAG_WINK, kochiya_sanae_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040005946445954/kaguya-pyon-0000.png',
).with_action(
    ACTION_TAG_PYON, houraisan_kaguya_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040010031566970/doremy-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, doremy_sweet_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040014393643068/chen-ran-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, chen_id, yakumo_ran_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040020983025744/kaguya-mokou-smug-0000.png',
).with_action(
    ACTION_TAG_SMUG, houraisan_kaguya_id, fujiwara_no_mokou_id,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040027450507374/mike-moon-nyan-0000.png',
).with_actions(
    (ACTION_TAG_MOON, goutokuji_mike_id, 0),
    (ACTION_TAG_NYAN, goutokuji_mike_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040030831247360/aya-wink-0001.png',
).with_action(
    ACTION_TAG_WINK, shameimaru_aya_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040035830730843/kagerou-wakasagihime-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, imaizumi_kagerou_id, wakasagihime_id),
    (ACTION_TAG_HANDHOLD, wakasagihime_id, imaizumi_kagerou_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040040922480680/tewi-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, inaba_tewi_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040046765150208/kagerou-wakasagihime-handhold-0002.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, imaizumi_kagerou_id, wakasagihime_id),
    (ACTION_TAG_HANDHOLD, wakasagihime_id, imaizumi_kagerou_id),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040052339511386/remilia-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, scarlet_remilia_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040057821466666/hina-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, kagiyama_hina_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040062993170603/aya-stare-0008.png',
).with_action(
    ACTION_TAG_STARE, shameimaru_aya_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040070236737606/okuu-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, reiuji_utsuho_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040075974545458/doremy-kagerou-sekibanki-wakasagihime-sleep-smug-0000.png',
).with_actions(
    (ACTION_TAG_SMUG, doremy_sweet_id, imaizumi_kagerou_id),
    (ACTION_TAG_SMUG, doremy_sweet_id, sekibanki_id),
    (ACTION_TAG_SMUG, doremy_sweet_id, wakasagihime_id),
    (ACTION_TAG_SLEEP, imaizumi_kagerou_id, 0),
    (ACTION_TAG_SLEEP, sekibanki_id, 0),
    (ACTION_TAG_SLEEP, wakasagihime_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040079258419210/hecatia-wink-0000.png',
).with_action(
    ACTION_TAG_WINK, lapislazuli_hecatia_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040085717651547/tsukasa-kon-0026.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040092420280340/chiruno-cry-0001.png',
).with_action(
    ACTION_TAG_CRY, chiruno_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040097784922283/wakasagihime-moon-0000.png',
).with_action(
    ACTION_TAG_MOON, wakasagihime_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040101026861227/chen-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, chen_id, 0,
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508040105712025670/shinmyoumaru-wakasagihime-bully-hungry-0000.png',
).with_actions(
    (ACTION_TAG_BULLY, wakasagihime_id, sukuna_shinmyoumaru_id),
    (ACTION_TAG_HUNGRY, wakasagihime_id, 0),
).with_creator(
    'Kemo Chiharu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451588706926703/kagerou-tewi-eat-hungry-0000.png',
).with_actions(
    (ACTION_TAG_EAT, inaba_tewi_id, 0),
    (ACTION_TAG_HUNGRY, imaizumi_kagerou_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451594805710938/wakasagihime-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, wakasagihime_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451599465447535/sekibanki-blush-0003.png',
).with_action(
    ACTION_TAG_BLUSH, sekibanki_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451606755020840/futo-tmiko-happy-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, mononobe_no_futo_id, 0),
    (ACTION_TAG_HAPPY, toyosatomimi_no_miko_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451612312604792/kagerou-blush-rawr-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, imaizumi_kagerou_id, 0),
    (ACTION_TAG_RAWR, imaizumi_kagerou_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451615986811100/kagerou-tewi-blush-handhold-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_BLUSH, inaba_tewi_id, imaizumi_kagerou_id),
    (ACTION_TAG_HANDHOLD, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_HANDHOLD, inaba_tewi_id, imaizumi_kagerou_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451629576224878/tewi-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, inaba_tewi_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451632990388396/mike-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, goutokuji_mike_id, 0,
).with_creator(
    'Haruwaka 064',
).with_editor(
    'Huyane Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451636736036934/ringo-eat-moon-0000.png',
).with_actions(
    (ACTION_TAG_EAT, ringo_id, 0),
    (ACTION_TAG_MOON, ringo_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451640221499412/kokoro-stare-0003.png',
).with_action(
    ACTION_TAG_STARE, hata_no_kokoro_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451644290105437/keiki-smug-0000.png',
).with_action(
    ACTION_TAG_SMUG, haniyasushin_keiki_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451650673573919/kagerou-rawr-0001.png',
).with_action(
    ACTION_TAG_RAWR, imaizumi_kagerou_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451661453070446/rumia-hungry-0001.png',
).with_action(
    ACTION_TAG_HUNGRY, rumia_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451670953299968/reimu-happy-0000.png',
).with_action(
    ACTION_TAG_HAPPY, hakurei_reimu_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451676468543549/eiki-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, shiki_eiki_yamaxanadu_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451684081467413/flandre-rawr-0000.png',
).with_action(
    ACTION_TAG_RAWR, scarlet_flandre_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451689106112644/tsukasa-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, kudamaki_tsukasa_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451695066353774/yuyuko-stare-0004.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451703266218024/kagerou-tewi-handhold-happy-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_HANDHOLD, inaba_tewi_id, imaizumi_kagerou_id),
    (ACTION_TAG_HAPPY, imaizumi_kagerou_id, inaba_tewi_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451706202226718/satori-stare-wink-0000.png',
).with_actions(
    (ACTION_TAG_STARE, komeiji_satori_id, 0),
    (ACTION_TAG_WINK, komeiji_satori_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451709414801488/kagerou-tewi-nom-0001.gif',
).with_action(
    ACTION_TAG_NOM, imaizumi_kagerou_id, inaba_tewi_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451719552696330/kagerou-tewi-carry-fluff-0000.png',
).with_actions(
    (ACTION_TAG_CARRY, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_FLUFF, inaba_tewi_id, imaizumi_kagerou_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451724837257276/tewi-kagerou-hug-0000.png',
).with_action(
    ACTION_TAG_HUG, imaizumi_kagerou_id, inaba_tewi_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451729350594680/reisen-stare-0009.png',
).with_action(
    ACTION_TAG_STARE, inaba_udongein_reisen_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451744122667118/parsee-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, mizuhashi_parsee_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451748036087928/reimu-murder-0000.png',
).with_action(
    ACTION_TAG_MURDER, hakurei_reimu_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451751643316334/kagerou-tewi-bite-0000.png',
).with_action(
    ACTION_TAG_BITE, imaizumi_kagerou_id, inaba_tewi_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451755749281862/chen-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, chen_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451760514269296/kagerou-carry-hungry-0000.png',
).with_actions(
    (ACTION_TAG_CARRY, imaizumi_kagerou_id, 0),
    (ACTION_TAG_HUNGRY, imaizumi_kagerou_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451767271292948/tsukasa-kon-0030.png',
).with_action(
    ACTION_TAG_KON, kudamaki_tsukasa_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451773122084946/remilia-stare-0016.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451779359150090/chen-nyan-0002.png',
).with_action(
    ACTION_TAG_NYAN, chen_id, 0,
).with_creator(
    'Haruwaka 064',
).with_editor(
    'Huyane Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451784811610383/kagerou-tewi-blush-bully-handhold-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, imaizumi_kagerou_id, inaba_tewi_id),
    (ACTION_TAG_BLUSH, inaba_tewi_id, inaba_tewi_id),
    (ACTION_TAG_BULLY, inaba_tewi_id, inaba_tewi_id),
    (ACTION_TAG_HANDHOLD, inaba_tewi_id, imaizumi_kagerou_id),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451788494344334/keine-stare-0007.png',
).with_action(
    ACTION_TAG_STARE, kamishirasawa_keine_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451797470023730/seiga-yoshika-hug-0004.png',
).with_action(
    ACTION_TAG_HUG, kaku_seiga_id, miyako_yoshika_id,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451805753774160/lily_white-blush-0000.png',
).with_action(
    ACTION_TAG_BLUSH, lily_white_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451811332198480/orin-nyan-0001.png',
).with_action(
    ACTION_TAG_NYAN, kaenbyou_rin_id, 0,
).with_creator(
    'Haruwaka 064',
).with_editor(
    'Huyane Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451816029950052/yuuka-stare-0013.png',
).with_action(
    ACTION_TAG_STARE, kazami_yuuka_id, 0,
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508451818617704468/mike-moon-nyan-stare-0000.png',
).with_actions(
    (ACTION_TAG_MOON, goutokuji_mike_id, 0),
    (ACTION_TAG_NYAN, goutokuji_mike_id, 0),
    (ACTION_TAG_STARE, goutokuji_mike_id, 0),
).with_creator(
    'Haruwaka 064',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944748063359167/dai-wriggle-kiss-0001.png',
).with_action(
    ACTION_TAG_KISS, daiyousei_id, wriggle_nightbug_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944753297850470/chiruno-wriggle-eat-0000.png',
).with_action(
    ACTION_TAG_EAT, chiruno_id, 0,
).with_character(
    wriggle_nightbug_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508947518518591632/wriggle-yuuka-hug-cry-cry_on-0000.png',
).with_actions(
    (ACTION_TAG_CRY, wriggle_nightbug_id, kazami_yuuka_id),
    (ACTION_TAG_CRY_ON, wriggle_nightbug_id, kazami_yuuka_id),
    (ACTION_TAG_HUG, wriggle_nightbug_id, kazami_yuuka_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944761304645662/orin-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, kaenbyou_rin_id, 0,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944764727464018/wriggle-cry-0000.png',
).with_action(
    ACTION_TAG_CRY, wriggle_nightbug_id, 0,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944768418185318/rumia-wriggle-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, rumia_id, wriggle_nightbug_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944772830859425/chiruno-wriggle-happy-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, chiruno_id, 0),
    (ACTION_TAG_HAPPY, wriggle_nightbug_id, 0),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944776580304936/chiruno-wriggle-handhold-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chiruno_id, wriggle_nightbug_id),
    (ACTION_TAG_HANDHOLD, wriggle_nightbug_id, chiruno_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944780229349518/chiruno-wriggle-handhold-kiss-0000.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, chiruno_id, wriggle_nightbug_id),
    (ACTION_TAG_HANDHOLD, wriggle_nightbug_id, chiruno_id),
    (ACTION_TAG_KISS, chiruno_id, wriggle_nightbug_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944784365191240/mystia-wriggle-bully-hungry-0000.png',
).with_actions(
    (ACTION_TAG_BULLY, lorelei_mystia_id, wriggle_nightbug_id),
    (ACTION_TAG_HUNGRY, lorelei_mystia_id, wriggle_nightbug_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944789867860018/sakuya-kyun-0000.png',
).with_action(
    ACTION_TAG_KYUN, izayoi_sakuya_id, 0,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944795677229196/momoyo-wriggle-blush-handhold-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, himemushi_momoyo_id, wriggle_nightbug_id),
    (ACTION_TAG_BLUSH, wriggle_nightbug_id, himemushi_momoyo_id),
    (ACTION_TAG_HANDHOLD, himemushi_momoyo_id, wriggle_nightbug_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944799364022403/nazrin-shou-blush-handhold-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, nazrin_id, toramaru_shou_id),
    (ACTION_TAG_HANDHOLD, toramaru_shou_id, nazrin_id),
    (ACTION_TAG_HANDHOLD, nazrin_id, toramaru_shou_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944803490955325/yuuka-wriggle-eat-blush-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, wriggle_nightbug_id, kazami_yuuka_id),
    (ACTION_TAG_EAT, kazami_yuuka_id, 0),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944806720569354/chiruno-wriggle-carry-hug-0000.png',
).with_actions(
    (ACTION_TAG_CARRY, wriggle_nightbug_id, chiruno_id),
    (ACTION_TAG_HUG, wriggle_nightbug_id, chiruno_id),
    (ACTION_TAG_HUG, chiruno_id, wriggle_nightbug_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944809870626976/wriggle-stare-0000.png',
).with_action(
    ACTION_TAG_STARE, wriggle_nightbug_id, 0,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944813666599033/yuuka-wriggle-hug-pat-0000.png',
).with_actions(
    (ACTION_TAG_HUG, kazami_yuuka_id, wriggle_nightbug_id),
    (ACTION_TAG_PAT, kazami_yuuka_id, wriggle_nightbug_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944817818832936/yamame-wriggle-lick-0000.png',
).with_action(
    ACTION_TAG_LICK, kurodani_yamame_id, kurodani_yamame_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944820662567073/wriggle-happy-stare-0000.png',
).with_actions(
    (ACTION_TAG_HAPPY, wriggle_nightbug_id, 0),
    (ACTION_TAG_STARE, wriggle_nightbug_id, 0),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944824231792721/wriggle-nyan-0000.png',
).with_action(
    ACTION_TAG_NYAN, wriggle_nightbug_id, 0,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944828317171722/dai-wriggle-kiss-0000.png',
).with_action(
    ACTION_TAG_KISS, daiyousei_id, wriggle_nightbug_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944831446122648/mamizou-fluff-0000.png',
).with_action(
    ACTION_TAG_FLUFF, futatsuiwa_mamizou_id, futatsuiwa_mamizou_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944834881257553/nazrin-shou-handhold-0000.png',
).with_action(
    ACTION_TAG_HANDHOLD, nazrin_id, toramaru_shou_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1508944846482837504/wriggle-yamame-bite-0000.png',
).with_action(
    ACTION_TAG_BITE, kurodani_yamame_id, wriggle_nightbug_id,
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094681416433674/wriggle-yuuka-cry-cry_on-0000.png',
).with_actions(
    (ACTION_TAG_CRY, wriggle_nightbug_id, kazami_yuuka_id),
    (ACTION_TAG_CRY_ON, wriggle_nightbug_id, kazami_yuuka_id),
).with_creator(
    'Bobotatamu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094665260110045/alice-marisa-patchouli-handhold-bully-0000.png',
).with_actions(
    (ACTION_TAG_BULLY, patchouli_knowledge_id, margatroid_alice_id),
    (ACTION_TAG_HANDHOLD, patchouli_knowledge_id, kirisame_marisa_id),
).with_creator(
    'Itsutsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094669789954058/yuyuko-youmu-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, saigyouji_yuyuko_id, konpaku_youmu_id,
).with_creator(
    'Itsutsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094672989945907/mokou-kaguya-bully-0000.png',
).with_actions(
    (ACTION_TAG_BULLY, fujiwara_no_mokou_id, houraisan_kaguya_id),
    (ACTION_TAG_BULLY, houraisan_kaguya_id, fujiwara_no_mokou_id),
).with_creator(
    'Itsutsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094676630736966/alice-marisa-kiss-blush-0000.png',
).with_actions(
    (ACTION_TAG_BLUSH, kirisame_marisa_id, margatroid_alice_id),
    (ACTION_TAG_KISS, margatroid_alice_id, kirisame_marisa_id),
).with_creator(
    'Itsutsu',
)


TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094684310638672/remilia-stare-0017.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'Itsutsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509094687410229288/satori-kyun-0000.png',
).with_action(
    ACTION_TAG_KYUN, komeiji_satori_id, 0,
).with_creator(
    'Itsutsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111447479652422/marisa-happy-0001.png',
).with_action(
    ACTION_TAG_HAPPY, kirisame_marisa_id, 0,
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111453435826277/yuyuko-carry-0000.png',
).with_action(
    ACTION_TAG_CARRY, saigyouji_yuyuko_id, saigyouji_yuyuko_id,
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111459467231332/reisen-point-stare-0000.png',
).with_actions(
    (ACTION_TAG_POINT, inaba_udongein_reisen_id, 0),
    (ACTION_TAG_STARE, inaba_udongein_reisen_id, 0),
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111463921451088/mokou-stare-0011.png',
).with_action(
    ACTION_TAG_STARE, fujiwara_no_mokou_id, 0,
).with_creator(
    'Dou (doudouzi)',
).with_editor(
    'Huyane Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111469940146176/yuyuko-yukari-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, saigyouji_yuyuko_id, yakumo_yukari_id,
).with_creator(
    'Dou (doudouzi)',
).with_editor(
    'Huyane Matsu',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111476089127083/yuyuko-yukari-dance_with-0000.png',
).with_actions(
    (ACTION_TAG_DANCE_WITH, saigyouji_yuyuko_id, yakumo_yukari_id),
    (ACTION_TAG_DANCE_WITH, yakumo_yukari_id, saigyouji_yuyuko_id),
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111481193599066/ran-kon-0040.png',
).with_action(
    ACTION_TAG_KON, yakumo_ran_id, 0,
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111485295493166/marisa-reimu-bully-0000.png',
).with_action(
    ACTION_TAG_BULLY, kirisame_marisa_id, hakurei_reimu_id,
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111488932220968/yuyuko-stare-0005.png',
).with_action(
    ACTION_TAG_STARE, saigyouji_yuyuko_id, 0,
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509111493453680650/yukari-yuyuko-kiss-0002.png',
).with_actions(
    (ACTION_TAG_KISS, saigyouji_yuyuko_id, yakumo_yukari_id),
    (ACTION_TAG_KISS, yakumo_yukari_id, saigyouji_yuyuko_id),
).with_creator(
    'Dou (doudouzi)',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509121380619259965/orin-satori-handhold-0001.png',
).with_actions(
    (ACTION_TAG_HANDHOLD, kaenbyou_rin_id, komeiji_satori_id),
    (ACTION_TAG_HANDHOLD, komeiji_satori_id, kaenbyou_rin_id),
).with_creator(
    'Sorrau',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509121384322961489/remilia-sleep-0000.png',
).with_action(
    ACTION_TAG_SLEEP, scarlet_remilia_id, 0,
).with_creator(
    'Sorrau',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509121387598446732/flandre-koishi-nom-0000.png',
).with_action(
    ACTION_TAG_NOM, komeiji_koishi_id, scarlet_flandre_id,
).with_creator(
    'Sorrau',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509121390605766716/koishi-satori-pat-0001.png',
).with_action(
    ACTION_TAG_PAT, komeiji_koishi_id, komeiji_satori_id,
).with_creator(
    'Sorrau',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509121394699534389/koishi-happy-0008.png',
).with_action(
    ACTION_TAG_HAPPY, komeiji_koishi_id, 0,
).with_creator(
    'Sorrau',
)

TOUHOU_ACTION_ALL.add(
    'https://cdn.discordapp.com/attachments/568837922288173058/1509121397958508594/remilia-stare-0018.png',
).with_action(
    ACTION_TAG_STARE, scarlet_remilia_id, 0,
).with_creator(
    'Sorrau',
)
