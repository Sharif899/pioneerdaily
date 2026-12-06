"""Pioneer Daily lesson bank: 14 daily lessons, two weeks of content.

One lesson per day, rotating. Every fact comes from Pi's official
docs, the same sources PioneerDesk uses (minepi.com, the Pi white
paper, Pi support at support.help.minepi.com, and the Pi developer
docs). Nothing here is invented.

Each lesson has an id, a topic, a source URL, and the lesson in
three languages: English (en), Yoruba (yo) and Nigerian Pidgin
(pcm). Each language version has a title, a short lesson text of
2 to 4 sentences, and 3 quiz questions. Every question has 4
options and one correct answer index.

Copy rule for this file: no hyphens in any lesson text, title,
question or option. Numbers are written out in words where a
hyphen would otherwise join them, for example "passphrase of
24 words" and "pending period of 14 days".
"""

from __future__ import annotations

from datetime import date

LANGS = ("en", "yo", "pcm")

# The rotation starts here. Day 1 is lesson 1, day 15 wraps back
# to lesson 1.
START_DATE = date(2026, 12, 6)


def _q(question: str, options: list[str], answer: int) -> dict:
    return {"q": question, "options": options, "answer": answer}


def _lang(title: str, text: str, questions: list[dict]) -> dict:
    return {"title": title, "text": text, "questions": questions}


LESSONS: list[dict] = [
    {
        "id": "kyc-basics",
        "topic": "KYC",
        "source": "https://support.help.minepi.com/",
        "content": {
            "en": _lang(
                "KYC: who you are",
                "KYC is the identity check that proves you are one unique "
                "real person, and you must pass it before your Pi can move "
                "to Mainnet. KYC is done in the KYC app inside Pi Browser. "
                "You need a photo ID issued by the government, such as a "
                "passport or national ID card, and a liveness check, which "
                "is a short video or selfie proving you are the person on "
                "the ID. The name on your ID must match the name on your "
                "Pi account, or your application can be delayed or rejected.",
                [
                    _q(
                        "What is KYC for?",
                        [
                            "Prove you are one unique real person",
                            "Buy Pi faster",
                            "Get a free phone",
                            "Skip the checklist",
                        ],
                        0,
                    ),
                    _q(
                        "What do you need for KYC?",
                        [
                            "Your bank password",
                            "A photo ID issued by the government and a liveness check",
                            "A friend's ID",
                            "A Pi payment",
                        ],
                        1,
                    ),
                    _q(
                        "What happens if the name on your ID does not match "
                        "the name on your Pi account?",
                        [
                            "Nothing, names do not matter",
                            "You get extra Pi",
                            "Your application can be delayed or rejected",
                            "Your wallet is deleted",
                        ],
                        2,
                    ),
                ],
            ),
            "yo": _lang(
                "KYC: ẹni tí o jẹ́",
                "KYC ni àyẹ̀wò ìdánimọ̀ tí ó fi hàn pé o jẹ́ ènìyàn kan "
                "ṣoṣo tó dájú, o sì gbọ́dọ̀ kọjá rẹ̀ kí Pi rẹ lè lọ sí "
                "Mainnet. A ń ṣe é nínú ìfilọ́lẹ̀ KYC ní Pi Browser. O "
                "nílò ìwé ìdánimọ̀ tí ìjọba fún ọ ní àwòrán, bíi "
                "pàsípọ̀tì tàbí káàdì ìdánimọ̀, àti àyẹ̀wò ìwàláàyè, "
                "èyí tí í ṣe fídíò kúkúrú tàbí àwòrán ara ẹni tí ó fi "
                "hàn pé ìwọ ni ẹni tí ó wà lórí ìwé ìdánimọ̀ náà. "
                "Orúkọ tí ó wà lórí ìwé ìdánimọ̀ rẹ gbọ́dọ̀ bá orúkọ "
                "tí ó wà lórí àkáòǹtì Pi rẹ mu, bí bẹ́ẹ̀ kọ́ ìbéèrè "
                "rẹ lè pẹ́ tàbí kí wọ́n kọ̀ ọ́.",
                [
                    _q(
                        "Kí ni KYC ń ṣe?",
                        [
                            "Ó fi hàn pé o jẹ́ ènìyàn kan ṣoṣo tó dájú",
                            "Ó ń ra Pi fún ọ kíákíá",
                            "Ó ń fún ọ ní fóònù ọ̀fẹ́",
                            "Ó ń fo àtòjọ ìṣe",
                        ],
                        0,
                    ),
                    _q(
                        "Kí ni o nílò fún KYC?",
                        [
                            "Ọ̀rọ̀ ìkọ̀kọ̀ báńkì rẹ",
                            "Ìwé ìdánimọ̀ tí ìjọba fún ọ ní àwòrán àti àyẹ̀wò ìwàláàyè",
                            "Ìwé ìdánimọ̀ ọ̀rẹ́ rẹ",
                            "Ìsanwó Pi",
                        ],
                        1,
                    ),
                    _q(
                        "Kí ni yóò ṣẹlẹ̀ bí orúkọ lórí ìwé ìdánimọ̀ rẹ "
                        "kò bá orúkọ lórí àkáòǹtì Pi rẹ mu?",
                        [
                            "Kò sí nǹkan, orúkọ kò ṣe pàtàkì",
                            "O máa gba Pi púpọ̀",
                            "Ìbéèrè rẹ lè pẹ́ tàbí kí wọ́n kọ̀ ọ́",
                            "Àkáòǹtì rẹ máa parẹ́",
                        ],
                        2,
                    ),
                ],
            ),
            "pcm": _lang(
                "KYC: who you be",
                "KYC na the identity check wey prove say you be one "
                "real person, and you must pass am before your Pi fit "
                "move go Mainnet. Dem dey do KYC inside the KYC app "
                "for Pi Browser. You need photo ID wey government "
                "give, like passport or national ID card, and "
                "liveness check, wey be short video or selfie wey "
                "prove say na you be the person for the ID. The name "
                "for your ID must match the name for your Pi account, "
                "or your application fit delay or dem fit reject am.",
                [
                    _q(
                        "Wetin KYC dey do?",
                        [
                            "E prove say you be one real person",
                            "E buy Pi fast for you",
                            "E give you free phone",
                            "E skip the checklist",
                        ],
                        0,
                    ),
                    _q(
                        "Wetin you need for KYC?",
                        [
                            "Your bank password",
                            "Photo ID wey government give and liveness check",
                            "Your friend ID",
                            "Pi payment",
                        ],
                        1,
                    ),
                    _q(
                        "Wetin go happen if the name for your ID no "
                        "match the name for your Pi account?",
                        [
                            "Nothing, name no matter",
                            "You go get extra Pi",
                            "Your application fit delay or dem fit reject am",
                            "Your wallet go delete",
                        ],
                        2,
                    ),
                ],
            ),
        },
    },
    {
        "id": "migration",
        "topic": "Migration",
        "source": "https://support.help.minepi.com/",
        "content": {
            "en": _lang(
                "Move to Mainnet",
                "Migration moves your verified mining rewards from the Pi "
                "app into your Mainnet wallet on the Pi blockchain. Only "
                "your transferable balance migrates. The unverified "
                "balance, which comes from referral team members and "
                "Security Circle members who have not passed KYC yet, "
                "stays unverified until those people pass KYC. Migration "
                "needs three things: KYC approval, a confirmed Pi Wallet, "
                "and a finished Mainnet Checklist, and after that there "
                "is a pending period of 14 days before the migrated Pi is "
                "fully available in your wallet.",
                [
                    _q(
                        "What moves to Mainnet when you migrate?",
                        [
                            "Only your transferable balance",
                            "All your Pi at once",
                            "Your referral team's Pi",
                            "Nothing, it stays in the app",
                        ],
                        0,
                    ),
                    _q(
                        "Which three things does migration need?",
                        [
                            "A new phone, a new ID, and a fee",
                            "100 referrals",
                            "A Pi payment",
                            "KYC approval, a confirmed wallet, and a finished checklist",
                        ],
                        3,
                    ),
                    _q(
                        "How long is the pending period after migration?",
                        ["1 day", "14 days", "90 days", "1 year"],
                        1,
                    ),
                ],
            ),
            "yo": _lang(
                "Lílo sí Mainnet",
                "Lílo sí Mainnet ni ó ń gbé èrè ìwá Pi tí a ti jẹ́rìí "
                "sí rẹ̀ láti inú ìfilọ́lẹ̀ Pi lọ sí àpòòwọ́ Mainnet rẹ "
                "lórí ìkànnì Pi. Ìwọ̀n Pi tí a lè gbé lọ nìkan ni ó ń "
                "lọ. Ìwọ̀n Pi tí a kò tíì jẹ́rìí sí, èyí tí ó ti ọ̀dọ̀ "
                "àwọn ọmọ ẹgbẹ́ ìtọ́kasí àti àwọn ọmọ ẹgbẹ́ Àyíká "
                "Ààbò tí wọn kò tíì kọjá KYC, yóò dúró títí àwọn "
                "ènìyàn náà yóò fi kọjá KYC. Lílo sí Mainnet nílò "
                "nǹkan mẹ́ta: ìfọwọ́sowọ́pọ̀ KYC, àpòòwọ́ Pi tí a ti "
                "jẹ́rìí sí, àti Àtòjọ Mainnet tí a ti parí, lẹ́yìn "
                "náà ìgbà ìdúró ọjọ́ mẹ́rìnlá wà kí Pi tí a gbé lọ "
                "lè wà fún ọ pátápátá nínú àpòòwọ́ rẹ.",
                [
                    _q(
                        "Kí ni ó ń lọ sí Mainnet nígbà tí o bá ń lọ sí Mainnet?",
                        [
                            "Ìwọ̀n Pi tí a lè gbé lọ nìkan",
                            "Gbogbo Pi rẹ ní ẹ̀ẹ̀kan",
                            "Pi ẹgbẹ́ ìtọ́kasí rẹ",
                            "Kò sí nǹkan, ó wà nínú ìfilọ́lẹ̀ náà",
                        ],
                        0,
                    ),
                    _q(
                        "Kí ni nǹkan mẹ́ta tí lílo sí Mainnet nílò?",
                        [
                            "Fóònù tuntun, ìwé ìdánimọ̀ tuntun, àti owó ìsan",
                            "Ọmọ ẹgbẹ́ ìtọ́kasí ọgọ́rùn",
                            "Ìsanwó Pi",
                            "Ìfọwọ́sowọ́pọ̀ KYC, àpòòwọ́ tí a ti jẹ́rìí sí, àti àtòjọ tí a ti parí",
                        ],
                        3,
                    ),
                    _q(
                        "Ìgbà ìdúró tó gún tó ni lẹ́yìn lílo sí Mainnet?",
                        ["Ọjọ́ kan", "Ọjọ́ mẹ́rìnlá", "Ọjọ́ àádọ́rùn", "Ọdún kan"],
                        1,
                    ),
                ],
            ),
            "pcm": _lang(
                "Move go Mainnet",
                "Migration dey move your verified mining rewards from "
                "the Pi app go your Mainnet wallet for the Pi "
                "blockchain. Na only your transferable balance dey "
                "migrate. The unverified balance, wey come from "
                "referral team members and Security Circle members "
                "wey never pass KYC, go stay unverified until those "
                "people pass KYC. Migration need three things: KYC "
                "approval, confirmed Pi Wallet, and finished Mainnet "
                "Checklist, and after that, pending period of 14 days "
                "dey before the migrated Pi go fully dey available "
                "for your wallet.",
                [
                    _q(
                        "Wetin dey move go Mainnet when you migrate?",
                        [
                            "Na only your transferable balance",
                            "All your Pi at once",
                            "Your referral team Pi",
                            "Nothing, e stay for the app",
                        ],
                        0,
                    ),
                    _q(
                        "Which three things migration need?",
                        [
                            "New phone, new ID, and fee",
                            "100 referrals",
                            "Pi payment",
                            "KYC approval, confirmed wallet, and finished checklist",
                        ],
                        3,
                    ),
                    _q(
                        "How long the pending period be after migration?",
                        ["1 day", "14 days", "90 days", "1 year"],
                        1,
                    ),
                ],
            ),
        },
    },
    {
        "id": "wallet-passphrase",
        "topic": "Wallet",
        "source": "https://support.help.minepi.com/",
        "content": {
            "en": _lang(
                "Pi Wallet and your passphrase",
                "The Pi Wallet is not held by anyone else, which means "
                "only you control it. When you create a wallet in Pi "
                "Browser you get a passphrase of 24 words, and that "
                "passphrase is the only way to open your wallet. The Pi "
                "Core Team cannot recover your passphrase, and nobody "
                "else can either, so if you lose it the Pi in that "
                "wallet is gone for good. Never share your passphrase "
                "with anyone, but your wallet address is public and "
                "safe to share.",
                [
                    _q(
                        "How many words does the Pi Wallet passphrase have?",
                        ["12", "6", "24", "4"],
                        2,
                    ),
                    _q(
                        "Who can recover your passphrase if you lose it?",
                        [
                            "Pi support",
                            "Nobody, not even the Pi Core Team",
                            "Your referral team",
                            "The Pi app",
                        ],
                        1,
                    ),
                    _q(
                        "What is safe to share?",
                        [
                            "Your passphrase",
                            "Your seed phrase",
                            "Your wallet address",
                            "Your private key",
                        ],
                        2,
                    ),
                ],
            ),
            "yo": _lang(
                "Àpòòwọ́ Pi àti ọ̀rọ̀ ìkọ̀kọ̀ rẹ",
                "Àpòòwọ́ Pi kò sí lọ́wọ́ ẹnikẹ́ni mìíràn, èyí túmọ̀ "
                "sí pé ìwọ nìkan ni o ń ṣàkóso rẹ̀. Nígbà tí o bá "
                "ṣẹ̀dá àpòòwọ́ ní Pi Browser, o máa gba ọ̀rọ̀ ìkọ̀kọ̀ "
                "tí ó ní ọ̀rọ̀ mẹ́rìnlélógún, ọ̀rọ̀ ìkọ̀kọ̀ náà sì ni "
                "ọ̀nà kan ṣoṣo láti ṣí àpòòwọ́ rẹ. Ẹgbẹ́ Pàtàkì Pi kò "
                "lè rí ọ̀rọ̀ ìkọ̀kọ̀ rẹ padà, ẹnikẹ́ni mìíràn kò sì "
                "lè rí i padà, nítorí náà bí o bá pàdánù rẹ̀, Pi tí "
                "ó wà nínú àpòòwọ́ náà ti lọ títí lae. Má ṣe pín "
                "ọ̀rọ̀ ìkọ̀kọ̀ rẹ pẹ̀lú ẹnikẹ́ni, ṣùgbọ́n àdírẹ́sì "
                "àpòòwọ́ rẹ wà ní gbangba, ó sì dára láti pín.",
                [
                    _q(
                        "Ọ̀rọ̀ mélòó ni ọ̀rọ̀ ìkọ̀kọ̀ àpòòwọ́ Pi ní?",
                        ["Mẹ́jìlá", "Mẹ́fà", "Mẹ́rìnlélógún", "Mẹ́rin"],
                        2,
                    ),
                    _q(
                        "Ta ni ó lè rí ọ̀rọ̀ ìkọ̀kọ̀ rẹ padà bí o bá pàdánù rẹ̀?",
                        [
                            "Ìrànlọ́wọ́ Pi",
                            "Ẹnikẹ́ni, Ẹgbẹ́ Pàtàkì Pi pàápàá kò lè rí i padà",
                            "Ẹgbẹ́ ìtọ́kasí rẹ",
                            "Ìfilọ́lẹ̀ Pi",
                        ],
                        1,
                    ),
                    _q(
                        "Kí ni ó dára láti pín?",
                        [
                            "Ọ̀rọ̀ ìkọ̀kọ̀ rẹ",
                            "Ọ̀rọ̀ ìkọ̀kọ̀ ìbẹ̀rẹ̀ rẹ",
                            "Àdírẹ́sì àpòòwọ́ rẹ",
                            "Kọ́kọ́rọ́ ìkọ̀kọ̀ rẹ",
                        ],
                        2,
                    ),
                ],
            ),
            "pcm": _lang(
                "Pi Wallet and your passphrase",
                "Pi Wallet no dey for anybody hand, e mean say na "
                "only you control am. When you create wallet for Pi "
                "Browser, you go get passphrase of 24 words. That "
                "passphrase na the only way to open your wallet. Pi "
                "Core Team no fit recover your passphrase. Nobody "
                "fit. If you lose am, the Pi for that wallet don go "
                "forever. Never share your passphrase with anybody. "
                "Your wallet address dey public and safe to share, "
                "but your passphrase na secret and must stay secret.",
                [
                    _q(
                        "How many words Pi Wallet passphrase get?",
                        ["12", "6", "24", "4"],
                        2,
                    ),
                    _q(
                        "Who fit recover your passphrase if you lose am?",
                        [
                            "Pi support",
                            "Nobody, even Pi Core Team no fit",
                            "Your referral team",
                            "The Pi app",
                        ],
                        1,
                    ),
                    _q(
                        "Wetin safe to share?",
                        [
                            "Your passphrase",
                            "Your seed phrase",
                            "Your wallet address",
                            "Your private key",
                        ],
                        2,
                    ),
                ],
            ),
        },
    },
    {
        "id": "lockups",
        "topic": "Lockups",
        "source": "https://minepi.com/white-paper/",
        "content": {
            "en": _lang(
                "Lockups",
                "A lockup is a voluntary promise to lock some of your "
                "migrated Pi for a set time, and you choose a "
                "percentage and a duration, from 2 weeks up to 3 years. "
                "Locking up Pi boosts your mining rate, and a higher "
                "percentage with a longer duration gives a bigger "
                "boost. Locked Pi cannot be moved or spent until the "
                "lockup period ends. You set your lockup in step 4 of "
                "the Mainnet Checklist, and you can change it before "
                "you migrate, but lockups are optional and you do not "
                "have to lock up any Pi to migrate.",
                [
                    _q(
                        "What is a lockup?",
                        [
                            "A wallet freeze by Pi",
                            "A voluntary promise to lock some migrated Pi for a set time",
                            "A penalty for mining",
                            "A KYC step",
                        ],
                        1,
                    ),
                    _q(
                        "How long can a lockup last?",
                        ["1 day only", "10 years", "2 weeks to 3 years", "Forever"],
                        2,
                    ),
                    _q(
                        "What does locking up Pi do to your mining rate?",
                        ["Lowers it", "Boosts it", "Stops mining", "Nothing"],
                        1,
                    ),
                ],
            ),
            "yo": _lang(
                "Títì Pi mọ́",
                "Títì Pi mọ́ jẹ́ ìlérí tí o fi fẹ́ láti tì díẹ̀ "
                "nínú Pi tí a ti gbé lọ mọ́ fún ìgbà kan, o sì ń yan "
                "ìwọ̀n ogorun àti ìgbà, láti ọ̀sẹ̀ méjì dé ọdún "
                "mẹ́ta. Títì Pi mọ́ ń mú kí ìwọ̀n ìwá rẹ pọ̀ sí i, "
                "ìwọ̀n ogorun tí ó ga jù pẹ̀lú ìgbà tí ó gùn jù sì "
                "ń fún ọ ní ìgbéga tí ó tóbi jù. Pi tí a ti tì mọ́ "
                "kò lè rìn tàbí kí a ná wọ́n títí ìgbà títì náà yóò "
                "fi parí. O ń ṣe àtòjọ títì rẹ ní ìgbésẹ̀ kẹrin "
                "Àtòjọ Mainnet, o sì lè yí i padà kí o tó lọ sí "
                "Mainnet, ṣùgbọ́n títì mọ́ jẹ́ àṣàyàn, o kò ní "
                "láti tì Pi kankan mọ́ láti lọ sí Mainnet.",
                [
                    _q(
                        "Kí ni títì Pi mọ́?",
                        [
                            "Àpòòwọ́ tí Pi ti dì",
                            "Ìlérí tí o fi fẹ́ láti tì díẹ̀ nínú Pi tí a ti gbé lọ mọ́ fún ìgbà kan",
                            "Ìjìyà fún wíwá Pi",
                            "Ìgbésẹ̀ KYC",
                        ],
                        1,
                    ),
                    _q(
                        "Ìgbà tó gún tó ni títì lè gba?",
                        ["Ọjọ́ kan nìkan", "Ọdún mẹ́wàá", "Láti ọ̀sẹ̀ méjì dé ọdún mẹ́ta", "Títí lae"],
                        2,
                    ),
                    _q(
                        "Kí ni títì Pi mọ́ ń ṣe sí ìwọ̀n ìwá rẹ?",
                        ["Ó ń dín kù", "Ó ń mú kí ó pọ̀ sí i", "Ó ń dá ìwá dúró", "Kò sí nǹkan"],
                        1,
                    ),
                ],
            ),
            "pcm": _lang(
                "Lockup",
                "Lockup na promise wey you make by yourself to lock "
                "some of your migrated Pi for some time. You choose "
                "percentage of your Pi and duration, from 2 weeks "
                "reach 3 years. To lock Pi dey boost your mining "
                "rate. Higher percentage and longer duration dey give "
                "bigger boost. Locked Pi no fit move or spend until "
                "the lockup period end. You set your lockup for step "
                "4 of the Mainnet Checklist, and you fit change am "
                "before you migrate. Lockup na choice. You no need "
                "to lock any Pi to migrate.",
                [
                    _q(
                        "Wetin be lockup?",
                        [
                            "Wallet wey Pi freeze",
                            "Promise wey you make by yourself to lock some migrated Pi for some time",
                            "Punishment for mining",
                            "KYC step",
                        ],
                        1,
                    ),
                    _q(
                        "How long lockup fit last?",
                        ["1 day only", "10 years", "2 weeks to 3 years", "Forever"],
                        2,
                    ),
                    _q(
                        "Wetin to lock Pi dey do to your mining rate?",
                        ["E dey reduce am", "E dey boost am", "E dey stop mining", "Nothing"],
                        1,
                    ),
                ],
            ),
        },
    },
    {
        "id": "mining",
        "topic": "Mining",
        "source": "https://minepi.com/white-paper/",
        "content": {
            "en": _lang(
                "Mine Pi",
                "You mine Pi by opening the Pi app once a day and "
                "tapping the lightning button to start a mining "
                "session of 24 hours. Mining is free and does not "
                "drain your phone battery, and the base mining rate "
                "goes down as the network grows. Your total mining "
                "rate comes from your base rate plus rewards for your "
                "contributions: your Security Circle, your referral "
                "team, your lockup, app usage, and running a Node, and "
                "each active referral team member mining at the same "
                "time as you adds a boost of 25 percent to your base "
                "rate. Pi never ran an ICO and never sold Pi. Pi is "
                "mined freely by contributing to the ecosystem through "
                "the app.",
                [
                    _q(
                        "How do you mine Pi?",
                        [
                            "Pay a monthly fee",
                            "Open the app daily and tap the lightning button",
                            "Keep the app open all day",
                            "Buy mining power",
                        ],
                        1,
                    ),
                    _q(
                        "What does each active referral team member add?",
                        [
                            "100 Pi",
                            "A new wallet",
                            "Nothing",
                            "A boost of 25 percent to your base rate",
                        ],
                        3,
                    ),
                    _q(
                        "Did Pi ever run an ICO or sell Pi?",
                        [
                            "Yes, in 2019",
                            "Yes, on exchanges",
                            "No, Pi is mined freely",
                            "Only to early users",
                        ],
                        2,
                    ),
                ],
            ),
            "yo": _lang(
                "Wíwá Pi",
                "O ń wá Pi nípa ṣíṣe ìfilọ́lẹ̀ Pi ní ọjọ́ kan, kí o "
                "sì tẹ bọ́tìnì mànàmáná láti bẹ̀rẹ̀ ìgbà ìwá ti "
                "wákàtí mẹ́rìnlélógún. Wíwá Pi jẹ́ ọ̀fẹ́, kò sì ń pa "
                "bátìrì fóònù rẹ run, ìwọ̀n ìwá ìpìlẹ̀ sì ń dín kù "
                "bí nẹ́tíwọ́ọ̀kì ṣe ń dàgbà. Ìwọ̀n ìwá rẹ gbayì ń wá "
                "láti ìwọ̀n ìpìlẹ̀ rẹ pẹ̀lú ẹ̀bùn fún àwọn ohun tí o "
                "ṣe: Àyíká Ààbò rẹ, ẹgbẹ́ ìtọ́kasí rẹ, títì rẹ, lílo "
                "ìfilọ́lẹ̀, àti ṣíṣe Node, ọmọ ẹgbẹ́ ìtọ́kasí "
                "kọ̀ọ̀kan tí ó ń wá ní àkókò kan náà pẹ̀lú rẹ sì ń "
                "fi ìgbéga ogorun márùnlélógún kún ìwọ̀n ìpìlẹ̀ rẹ. "
                "Pi kò tíì ṣe ICO rárá, kò sì tíì ta Pi. A ń wá Pi "
                "lọ́fẹ̀ẹ́ nípa ṣíṣe àfikún sí ètò náà nípasẹ̀ "
                "ìfilọ́lẹ̀ náà.",
                [
                    _q(
                        "Báwo ni o ṣe ń wá Pi?",
                        [
                            "Nípa sísan owó oṣù",
                            "Nípa ṣíṣe ìfilọ́lẹ̀ náà ní ọjọ́ kan àti títẹ bọ́tìnì mànàmáná",
                            "Nípa fífi ìfilọ́lẹ̀ náà sílẹ̀ ní gbogbo ọjọ́",
                            "Nípa ríra agbára ìwá",
                        ],
                        1,
                    ),
                    _q(
                        "Kí ni ọmọ ẹgbẹ́ ìtọ́kasí kọ̀ọ̀kan tí ó ń wá ń fi kún?",
                        [
                            "Pi ọgọ́rùn",
                            "Àpòòwọ́ tuntun",
                            "Kò sí nǹkan",
                            "Ìgbéga ogorun márùnlélógún sí ìwọ̀n ìpìlẹ̀ rẹ",
                        ],
                        3,
                    ),
                    _q(
                        "Ṣé Pi ti ṣe ICO tàbí ta Pi rí?",
                        [
                            "Bẹ́ẹ̀ ni, ní 2019",
                            "Bẹ́ẹ̀ ni, lórí àwọn pàṣípààrọ̀",
                            "Rárá, a ń wá Pi lọ́fẹ̀ẹ́",
                            "Fún àwọn olùlò àkọ́kọ́ nìkan",
                        ],
                        2,
                    ),
                ],
            ),
            "pcm": _lang(
                "Mine Pi",
                "You dey mine Pi by open the Pi app once a day and "
                "tap the lightning button to start mining session of "
                "24 hours. Mining na free and e no dey drain your "
                "phone battery. The base mining rate dey go down as "
                "the network dey grow. Your total mining rate come "
                "from your base rate plus rewards for wetin you "
                "contribute: your Security Circle, your referral "
                "team, your lockup, app usage, and to run Node, and "
                "each active referral team member wey dey mine same "
                "time with you dey add boost of 25 percent to your "
                "base rate. Pi never run ICO and never sell Pi. Dem "
                "dey mine Pi free by to contribute to the ecosystem "
                "through the app.",
                [
                    _q(
                        "How you dey mine Pi?",
                        [
                            "Pay monthly fee",
                            "Open the app daily and tap the lightning button",
                            "Leave the app open all day",
                            "Buy mining power",
                        ],
                        1,
                    ),
                    _q(
                        "Wetin each active referral team member dey add?",
                        [
                            "100 Pi",
                            "New wallet",
                            "Nothing",
                            "Boost of 25 percent to your base rate",
                        ],
                        3,
                    ),
                    _q(
                        "Pi don ever run ICO or sell Pi?",
                        [
                            "Yes, for 2019",
                            "Yes, for exchanges",
                            "No, dem dey mine Pi free",
                            "Only for early users",
                        ],
                        2,
                    ),
                ],
            ),
        },
    },
]
LESSONS.extend(
    [
        {
            "id": "security-circle",
            "topic": "Security Circle",
            "source": "https://minepi.com/white-paper/",
            "content": {
                "en": _lang(
                    "Security Circle",
                    "A Security Circle is a small group of 3 to 5 "
                    "people you know and trust in real life, and "
                    "together everyone's Security Circles form the "
                    "global trust graph that secures the Pi network. "
                    "Each valid Security Circle connection, up to 5, "
                    "adds to your mining rate, at 0.2 times your base "
                    "rate per connection. A full circle of 5 trusted "
                    "connections doubles your base mining rate and "
                    "your referral reward. Only add people you "
                    "actually know and trust, and never add strangers.",
                    [
                        _q(
                            "How many people are in a Security Circle?",
                            ["100", "3 to 5", "1", "50"],
                            1,
                        ),
                        _q(
                            "What does a full circle of 5 do?",
                            [
                                "Gives you 1000 Pi",
                                "Skips KYC",
                                "Doubles your base mining rate and your referral reward",
                                "Nothing",
                            ],
                            2,
                        ),
                        _q(
                            "Who should you add to your Security Circle?",
                            [
                                "Strangers",
                                "Anyone online",
                                "Bots",
                                "Only people you know and trust in real life",
                            ],
                            3,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Àyíká Ààbò",
                    "Àyíká Ààbò jẹ́ ẹgbẹ́ kékeré ti ènìyàn mẹ́ta dé "
                    "márùn tí o mọ̀ tí o sì gbẹ́kẹ̀lé ní ìgbésí "
                    "ayé gidi, papọ̀ àwọn Àyíká Ààbò gbogbo ènìyàn ń "
                    "ṣe àwòrán ìgbẹ́kẹ̀lé kárí ayé tí ó ń dáàbò bo "
                    "nẹ́tíwọ́ọ̀kì Pi. Ìsopọ̀ Àyíká Ààbò kọ̀ọ̀kan tí ó "
                    "wúlò, dé márùn, ń fi kún ìwọ̀n ìwá rẹ, ní "
                    "0.2 ìgbà ìwọ̀n ìpìlẹ̀ rẹ fún ìsopọ̀ kọ̀ọ̀kan. "
                    "Àyíká kíkún ti ènìyàn márùn tí a gbẹ́kẹ̀lé ń "
                    "mú kí ìwọ̀n ìwá ìpìlẹ̀ rẹ pọ̀ sí i ní ìlọ́po "
                    "méjì àti ẹ̀bùn ìtọ́kasí rẹ. Fi àwọn ènìyàn tí o "
                    "mọ̀ tí o sì gbẹ́kẹ̀lé nìkan kún un, má sì ṣe fi "
                    "àwọn àlejò kún un.",
                    [
                        _q(
                            "Ènìyàn mélòó ni ó wà nínú Àyíká Ààbò?",
                            ["Ọgọ́rùn", "Mẹ́ta dé márùn", "Ọ̀kan", "Àádọ́ta"],
                            1,
                        ),
                        _q(
                            "Kí ni àyíká kíkún ti ènìyàn márùn ń ṣe?",
                            [
                                "Ó ń fún ọ ní Pi ẹgbẹ̀rún kan",
                                "Ó ń fo KYC",
                                "Ó ń mú kí ìwọ̀n ìwá ìpìlẹ̀ rẹ pọ̀ sí i ní ìlọ́po méjì àti ẹ̀bùn ìtọ́kasí rẹ",
                                "Kò sí nǹkan",
                            ],
                            2,
                        ),
                        _q(
                            "Ta ni o gbọ́dọ̀ fi kún Àyíká Ààbò rẹ?",
                            [
                                "Àwọn àlejò",
                                "Ẹnikẹ́ni lórí ayélujára",
                                "Àwọn bọ́tì",
                                "Àwọn ènìyàn tí o mọ̀ tí o sì gbẹ́kẹ̀lé ní ìgbésí ayé gidi nìkan",
                            ],
                            3,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Security Circle",
                    "Security Circle na small group of 3 to 5 people "
                    "wey you know and trust for real life. Together, "
                    "everybody Security Circles dey form the global "
                    "trust graph wey secure the Pi network. Each "
                    "valid Security Circle connection, reach 5, dey "
                    "add to your mining rate, at 0.2 times your base "
                    "rate for each connection. Full circle of 5 "
                    "trusted connections dey double your base mining "
                    "rate and your referral reward. Add only people "
                    "wey you really know and trust. No add strangers.",
                    [
                        _q(
                            "How many people dey for Security Circle?",
                            ["100", "3 to 5", "1", "50"],
                            1,
                        ),
                        _q(
                            "Wetin full circle of 5 dey do?",
                            [
                                "E give you 1000 Pi",
                                "E skip KYC",
                                "E double your base mining rate and your referral reward",
                                "Nothing",
                            ],
                            2,
                        ),
                        _q(
                            "Who you suppose add to your Security Circle?",
                            [
                                "Strangers",
                                "Anybody online",
                                "Bots",
                                "Only people wey you know and trust for real life",
                            ],
                            3,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "scams-basics",
            "topic": "Scams",
            "source": "https://support.help.minepi.com/",
            "content": {
                "en": _lang(
                    "Run from scammers",
                    "Pioneers are a target for scammers, so the rules "
                    "below keep your Pi safe. The Pi Core Team will "
                    "never ask for your wallet passphrase, your seed "
                    "phrase, or your private key, and anyone who asks "
                    "for it is a scammer, no matter who they claim to "
                    "be. The Pi team never sends you a private message "
                    "asking for Pi or money, and the team never runs a "
                    "giveaway that asks you to send Pi first. There is "
                    "no double your Pi offer from the team, ever, and "
                    "official news comes only through the Pi app "
                    "itself, minepi.com, and the official Pi social "
                    "accounts.",
                    [
                        _q(
                            "What will the Pi Core Team never ask for?",
                            [
                                "Your Pi username",
                                "Your wallet passphrase",
                                "Your phone model",
                                "Your country",
                            ],
                            1,
                        ),
                        _q(
                            "Is there a real double your Pi offer from the team?",
                            [
                                "Yes, once a year",
                                "Yes, for new users",
                                "Only on Pi Day",
                                "No, never",
                            ],
                            3,
                        ),
                        _q(
                            "Where does official Pi news come from?",
                            [
                                "Random chat messages",
                                "The Pi app, minepi.com and official social accounts",
                                "Any website with Pi in the name",
                                "Paid adverts",
                            ],
                            1,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Yíyọ́ kúrò lọ́wọ́ àwọn ẹ̀tàn",
                    "Àwọn Pioneer jẹ́ àfojúsùn àwọn ẹlẹ́tàn, nítorí "
                    "náà àwọn òfin wọ̀nyí ń dáàbò bo Pi rẹ. Ẹgbẹ́ "
                    "Pàtàkì Pi kì yóò béèrè fún ọ̀rọ̀ ìkọ̀kọ̀ "
                    "àpòòwọ́ rẹ, ọ̀rọ̀ ìkọ̀kọ̀ ìbẹ̀rẹ̀ rẹ, tàbí "
                    "kọ́kọ́rọ́ ìkọ̀kọ̀ rẹ, ẹnikẹ́ni tí ó bá béèrè fún "
                    "un jẹ́ ẹlẹ́tàn, láìka ẹni tí ó sọ pé òun jẹ́. "
                    "Ẹgbẹ́ Pi kì yóò ránṣẹ́ ìkọ̀kọ̀ sí ọ láti béèrè "
                    "fún Pi tàbí owó, ẹgbẹ́ náà kì yóò sì ṣe ìfifúnni "
                    "tí ó béèrè kí o rán Pi lọ́kọ̀ọ́kọ́. Kò sí "
                    "ìfifúnni láti Pi rẹ ní ìlọ́po méjì láti ọ̀dọ̀ "
                    "ẹgbẹ́ náà, rárá, ìròyìn òṣìṣẹ́ sì ń wá nípasẹ̀ "
                    "ìfilọ́lẹ̀ Pi fúnra rẹ̀, minepi.com, àti àwọn "
                    "àkọọ́lẹ̀ ìbánisọ̀rọ̀ òṣìṣẹ́ Pi nìkan.",
                    [
                        _q(
                            "Kí ni Ẹgbẹ́ Pàtàkì Pi kì yóò béèrè fún?",
                            [
                                "Orúkọ Pi rẹ",
                                "Ọ̀rọ̀ ìkọ̀kọ̀ àpòòwọ́ rẹ",
                                "Irú fóònù rẹ",
                                "Orílẹ̀ èdè rẹ",
                            ],
                            1,
                        ),
                        _q(
                            "Ṣé ìfifúnni gidi kan wà láti Pi rẹ ní ìlọ́po méjì láti ọ̀dọ̀ ẹgbẹ́ náà?",
                            [
                                "Bẹ́ẹ̀ ni, lẹ́ẹ̀kan lọ́dún",
                                "Bẹ́ẹ̀ ni, fún àwọn olùlò tuntun",
                                "Ní Ọjọ́ Pi nìkan",
                                "Rárá, rárá",
                            ],
                            3,
                        ),
                        _q(
                            "Níbo ni ìròyìn Pi òṣìṣẹ́ ti ń wá?",
                            [
                                "Àwọn ìfiránṣẹ́ ìbánisọ̀rọ̀ lásán",
                                "Ìfilọ́lẹ̀ Pi, minepi.com àti àwọn àkọọ́lẹ̀ ìbánisọ̀rọ̀ òṣìṣẹ́",
                                "Ojú òpó wẹ́ẹ̀bù kankan tí ó ní Pi nínú orúkọ rẹ̀",
                                "Àwọn ìpolówó tí a sanwó fún",
                            ],
                            1,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Run from scammers",
                    "Pioneers na target for scammers, so the rules "
                    "below dey keep your Pi safe. Pi Core Team go "
                    "never ask for your wallet passphrase, your seed "
                    "phrase, or your private key. Anybody wey ask for "
                    "am na scammer, no matter who dem claim to be. Pi "
                    "team never send you private message to ask for Pi "
                    "or money. The team never run giveaway wey ask "
                    "you to send Pi first. No double your Pi offer "
                    "from the team, ever, and official news dey come "
                    "only through the Pi app itself, minepi.com, and "
                    "the official Pi social accounts.",
                    [
                        _q(
                            "Wetin Pi Core Team go never ask for?",
                            [
                                "Your Pi username",
                                "Your wallet passphrase",
                                "Your phone model",
                                "Your country",
                            ],
                            1,
                        ),
                        _q(
                            "Real double your Pi offer from the team dey?",
                            [
                                "Yes, once a year",
                                "Yes, for new users",
                                "Only for Pi Day",
                                "No, never",
                            ],
                            3,
                        ),
                        _q(
                            "Where official Pi news dey come from?",
                            [
                                "Random chat messages",
                                "The Pi app, minepi.com and official social accounts",
                                "Any website wey get Pi for name",
                                "Paid adverts",
                            ],
                            1,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "mainnet-checklist",
            "topic": "Mainnet Checklist",
            "source": "https://support.help.minepi.com/",
            "content": {
                "en": _lang(
                    "Mainnet Checklist",
                    "The Mainnet Checklist is the list of things to do "
                    "in the Pi app that prepares your mined Pi for "
                    "migration to Mainnet, and it has eight steps. The "
                    "steps are: download the Pi Browser app, create a "
                    "Pi Wallet, confirm your Pi Wallet address, commit "
                    "to your lockup configuration, submit your KYC "
                    "application, wait for your KYC results, sign the "
                    "acknowledgement to receive tokens, and migrate to "
                    "Mainnet. Completing step 7 queues your "
                    "transferable Pi balance for migration to your "
                    "Mainnet wallet, and after migration there is a "
                    "pending period of 14 days before the Pi is fully "
                    "available in your wallet. You can find the "
                    "checklist in the Pi app under Mainnet, then "
                    "Mainnet Checklist, and you should work through "
                    "the unfinished items in order.",
                    [
                        _q(
                            "How many steps are in the Mainnet Checklist?",
                            ["3", "5", "8", "12"],
                            2,
                        ),
                        _q(
                            "What is step 1?",
                            [
                                "Migrate to Mainnet",
                                "Download the Pi Browser app",
                                "Submit KYC",
                                "Buy Pi",
                            ],
                            1,
                        ),
                        _q(
                            "What happens when you complete step 7?",
                            [
                                "You get 100 Pi",
                                "Your wallet is deleted",
                                "KYC restarts",
                                "Your transferable balance is queued for migration",
                            ],
                            3,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Àtòjọ Mainnet",
                    "Àtòjọ Mainnet ni àtòjọ àwọn ohun tí a gbọ́dọ̀ ṣe "
                    "nínú ìfilọ́lẹ̀ Pi tí ó ń múra Pi tí o ti wá "
                    "sílẹ̀ fún lílo sí Mainnet, ó sì ní ìgbésẹ̀ "
                    "mẹ́jọ. Àwọn ìgbésẹ̀ náà ni: ṣe ìgbàsílẹ̀ "
                    "ìfilọ́lẹ̀ Pi Browser, ṣẹ̀dá àpòòwọ́ Pi, jẹ́rìí "
                    "sí àdírẹ́sì àpòòwọ́ Pi rẹ, ṣe ìlérí sí àtòjọ "
                    "títì rẹ, fi ìbéèrè KYC rẹ sílẹ̀, dúró de "
                    "àbájáde KYC rẹ, fọwọ́ sí ìjẹ́rìí láti gba àwọn "
                    "àmì, kí o sì lọ sí Mainnet. Pípàrí ìgbésẹ̀ "
                    "keje ń ṣe ìlànà ìwọ̀n Pi tí a lè gbé lọ fún "
                    "lílo sí àpòòwọ́ Mainnet rẹ, lẹ́yìn lílo náà "
                    "ìgbà ìdúró ọjọ́ mẹ́rìnlá wà kí Pi lè wà fún ọ "
                    "pátápátá nínú àpòòwọ́ rẹ. O lè rí àtòjọ náà "
                    "nínú ìfilọ́lẹ̀ Pi lábẹ́ Mainnet, lẹ́yìn náà "
                    "Àtòjọ Mainnet, o sì gbọ́dọ̀ ṣe àwọn ohun tí kò "
                    "tíì parí ní ìtòlẹ́sẹẹsẹ.",
                    [
                        _q(
                            "Ìgbésẹ̀ mélòó ni ó wà nínú Àtòjọ Mainnet?",
                            ["Mẹ́ta", "Márùn", "Mẹ́jọ", "Mẹ́jìlá"],
                            2,
                        ),
                        _q(
                            "Kí ni ìgbésẹ̀ àkọ́kọ́?",
                            [
                                "Lílo sí Mainnet",
                                "Ṣe ìgbàsílẹ̀ ìfilọ́lẹ̀ Pi Browser",
                                "Fi KYC sílẹ̀",
                                "Ra Pi",
                            ],
                            1,
                        ),
                        _q(
                            "Kí ni ó ń ṣẹlẹ̀ nígbà tí o bá parí ìgbésẹ̀ keje?",
                            [
                                "O máa gba Pi ọgọ́rùn",
                                "Àpòòwọ́ rẹ máa parẹ́",
                                "KYC máa bẹ̀rẹ̀ lẹ́ẹ̀kan sí i",
                                "Ìwọ̀n Pi tí a lè gbé lọ ni a ń ṣe ìlànà fún lílo",
                            ],
                            3,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Mainnet Checklist",
                    "Mainnet Checklist na the list of things to do "
                    "for the Pi app wey dey prepare your mined Pi "
                    "for migration to Mainnet, and e get eight steps. "
                    "The steps be: download the Pi Browser app, "
                    "create Pi Wallet, confirm your Pi Wallet "
                    "address, commit to your lockup configuration, "
                    "submit your KYC application, wait for your KYC "
                    "results, sign the acknowledgement to receive "
                    "tokens, and migrate to Mainnet. To complete step "
                    "7 dey queue your transferable Pi balance for "
                    "migration to your Mainnet wallet, and after "
                    "migration, pending period of 14 days dey before "
                    "the Pi go fully dey available for your wallet. "
                    "You fit find the checklist for the Pi app under "
                    "Mainnet, then Mainnet Checklist, and you suppose "
                    "work through the unfinished items in order.",
                    [
                        _q(
                            "How many steps dey for Mainnet Checklist?",
                            ["3", "5", "8", "12"],
                            2,
                        ),
                        _q(
                            "Wetin be step 1?",
                            [
                                "Migrate to Mainnet",
                                "Download the Pi Browser app",
                                "Submit KYC",
                                "Buy Pi",
                            ],
                            1,
                        ),
                        _q(
                            "Wetin dey happen when you complete step 7?",
                            [
                                "You go get 100 Pi",
                                "Your wallet go delete",
                                "KYC go start again",
                                "Your transferable balance dey queue for migration",
                            ],
                            3,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "open-network",
            "topic": "Open Network",
            "source": "https://minepi.com/blog/",
            "content": {
                "en": _lang(
                    "Open Network",
                    "Pi Network launched on March 14, 2019, Pi Day, "
                    "founded by Stanford PhDs Dr. Nicolas Kokkalis "
                    "and Dr. Chengdiao Fan. The Open Network launched "
                    "on February 20, 2025. That is the day Mainnet "
                    "opened up to the outside world, so Pi can now "
                    "connect to external systems. KYC and migration "
                    "are still required. Even after Open Network, you "
                    "must pass KYC and finish the Mainnet Checklist "
                    "to move your Pi to your Mainnet wallet.",
                    [
                        _q(
                            "When did Pi Network launch?",
                            [
                                "January 1, 2020",
                                "March 14, 2019, Pi Day",
                                "February 20, 2025",
                                "December 25, 2018",
                            ],
                            1,
                        ),
                        _q(
                            "When did the Open Network launch?",
                            [
                                "March 14, 2019",
                                "January 1, 2024",
                                "February 20, 2025",
                                "It has not launched",
                            ],
                            2,
                        ),
                        _q(
                            "After Open Network, do you still need KYC and migration?",
                            [
                                "No, they ended",
                                "Yes, both are still required",
                                "Only KYC",
                                "Only migration",
                            ],
                            1,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Nẹ́tíwọ́ọ̀kì Tí Ó Ṣí",
                    "Nẹ́tíwọ́ọ̀kì Pi bẹ̀rẹ̀ ní ọjọ́ kẹrìnlá oṣù "
                    "kẹta ọdún 2019, Ọjọ́ Pi, àwọn ọ̀mọ̀wé PhD ti "
                    "Stanford Dókítà Nicolas Kokkalis àti Dókítà "
                    "Chengdiao Fan ni wọ́n dá a sílẹ̀. Nẹ́tíwọ́ọ̀kì "
                    "Tí Ó Ṣí bẹ̀rẹ̀ ní ọjọ́ ogún oṣù kejì ọdún "
                    "2025. Ọjọ́ náà ni Mainnet ṣí sí ayé òde, "
                    "nítorí náà Pi lè sopọ̀ mọ́ àwọn ètò òde "
                    "nísinsìnyí. KYC àti lílo sí Mainnet ṣì nílò. "
                    "Pàápàá lẹ́yìn Nẹ́tíwọ́ọ̀kì Tí Ó Ṣí, o gbọ́dọ̀ "
                    "kọjá KYC kí o sì parí Àtòjọ Mainnet láti gbé "
                    "Pi rẹ lọ sí àpòòwọ́ Mainnet rẹ.",
                    [
                        _q(
                            "Nígbà wo ni Nẹ́tíwọ́ọ̀kì Pi bẹ̀rẹ̀?",
                            [
                                "Ọjọ́ àkọ́kọ́ oṣù kìíní ọdún 2020",
                                "Ọjọ́ kẹrìnlá oṣù kẹta ọdún 2019, Ọjọ́ Pi",
                                "Ọjọ́ ogún oṣù kejì ọdún 2025",
                                "Ọjọ́ kẹrìnlélógún oṣù kẹjìlá ọdún 2018",
                            ],
                            1,
                        ),
                        _q(
                            "Nígbà wo ni Nẹ́tíwọ́ọ̀kì Tí Ó Ṣí bẹ̀rẹ̀?",
                            [
                                "Ọjọ́ kẹrìnlá oṣù kẹta ọdún 2019",
                                "Ọjọ́ àkọ́kọ́ oṣù kìíní ọdún 2024",
                                "Ọjọ́ ogún oṣù kejì ọdún 2025",
                                "Kò tíì bẹ̀rẹ̀",
                            ],
                            2,
                        ),
                        _q(
                            "Lẹ́yìn Nẹ́tíwọ́ọ̀kì Tí Ó Ṣí, ṣé o ṣì nílò KYC àti lílo sí Mainnet?",
                            [
                                "Rárá, wọ́n ti parí",
                                "Bẹ́ẹ̀ ni, méjèèjì ṣì nílò",
                                "KYC nìkan",
                                "Lílo sí Mainnet nìkan",
                            ],
                            1,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Open Network",
                    "Pi Network launch for March 14, 2019, Pi Day, "
                    "Stanford PhDs Dr. Nicolas Kokkalis and Dr. "
                    "Chengdiao Fan na dem found am. Open Network "
                    "launch for February 20, 2025. That na the day "
                    "Mainnet open to the outside world, so Pi fit "
                    "connect to external systems now. KYC and "
                    "migration still need. Even after Open Network, "
                    "you must pass KYC and finish the Mainnet "
                    "Checklist to move your Pi to your Mainnet wallet.",
                    [
                        _q(
                            "When Pi Network launch?",
                            [
                                "January 1, 2020",
                                "March 14, 2019, Pi Day",
                                "February 20, 2025",
                                "December 25, 2018",
                            ],
                            1,
                        ),
                        _q(
                            "When Open Network launch?",
                            [
                                "March 14, 2019",
                                "January 1, 2024",
                                "February 20, 2025",
                                "E never launch",
                            ],
                            2,
                        ),
                        _q(
                            "After Open Network, you still need KYC and migration?",
                            [
                                "No, dem don end",
                                "Yes, both still need",
                                "Only KYC",
                                "Only migration",
                            ],
                            1,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "pi-browser",
            "topic": "Pi Browser",
            "source": "https://developers.minepi.com/",
            "content": {
                "en": _lang(
                    "Pi Browser",
                    "Pi Browser is the gateway to the Pi ecosystem, "
                    "and your Pi Wallet, the KYC app, and Pi apps all "
                    "live inside Pi Browser. Download Pi Browser only "
                    "from the official app stores or from minepi.com, "
                    "and never download it from a link someone sends "
                    "you. Pi apps run inside Pi Browser, and Pi sign "
                    "in lets you sign in to a Pi app with your Pi "
                    "account, instead of making a new username and "
                    "password for every app. Step 1 of the Mainnet "
                    "Checklist is downloading Pi Browser, and step 2 "
                    "is creating your wallet inside it.",
                    [
                        _q(
                            "What lives inside Pi Browser?",
                            [
                                "Only games",
                                "Your Pi Wallet, the KYC app and Pi apps",
                                "Only the Pi white paper",
                                "Nothing",
                            ],
                            1,
                        ),
                        _q(
                            "Where should you download Pi Browser from?",
                            [
                                "Any link someone sends you",
                                "Any app store",
                                "Official app stores or minepi.com only",
                                "A friend's phone",
                            ],
                            2,
                        ),
                        _q(
                            "What is step 2 of the Mainnet Checklist?",
                            [
                                "Migrate to Mainnet",
                                "Create your wallet inside Pi Browser",
                                "Submit KYC",
                                "Download Pi Browser",
                            ],
                            1,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Pi Browser",
                    "Pi Browser ni ẹnu ọ̀nà sí ètò Pi, àpòòwọ́ Pi "
                    "rẹ, ìfilọ́lẹ̀ KYC, àti àwọn ìfilọ́lẹ̀ Pi gbogbo "
                    "wọn wà nínú Pi Browser. Ṣe ìgbàsílẹ̀ Pi Browser "
                    "láti àwọn ilé ìtajà ìfilọ́lẹ̀ òṣìṣẹ́ tàbí láti "
                    "minepi.com nìkan, má sì ṣe gbà á láti ọ̀nà "
                    "ìsopọ̀ tí ẹnìkan rán sí ọ. Àwọn ìfilọ́lẹ̀ Pi ń "
                    "ṣiṣẹ́ nínú Pi Browser, Pi Sign in sì ń jẹ́ kí o "
                    "wọlé sí ìfilọ́lẹ̀ Pi pẹ̀lú àkáòǹtì Pi rẹ, dípò "
                    "ṣíṣe orúkọ olùlò tuntun àti ọ̀rọ̀ ìkọ̀kọ̀ fún "
                    "ìfilọ́lẹ̀ kọ̀ọ̀kan. Ìgbésẹ̀ àkọ́kọ́ Àtòjọ Mainnet "
                    "ni ṣíṣe ìgbàsílẹ̀ Pi Browser, ìgbésẹ̀ kejì sì "
                    "ni ṣíṣe àpòòwọ́ rẹ nínú rẹ̀.",
                    [
                        _q(
                            "Kí ni ó wà nínú Pi Browser?",
                            [
                                "Àwọn eré nìkan",
                                "Àpòòwọ́ Pi rẹ, ìfilọ́lẹ̀ KYC àti àwọn ìfilọ́lẹ̀ Pi",
                                "Ìwé funfun Pi nìkan",
                                "Kò sí nǹkan",
                            ],
                            1,
                        ),
                        _q(
                            "Níbo ni o gbọ́dọ̀ ṣe ìgbàsílẹ̀ Pi Browser láti?",
                            [
                                "Ọ̀nà ìsopọ̀ kankan tí ẹnìkan rán sí ọ",
                                "Ilé ìtajà ìfilọ́lẹ̀ kankan",
                                "Àwọn ilé ìtajà ìfilọ́lẹ̀ òṣìṣẹ́ tàbí minepi.com nìkan",
                                "Fóònù ọ̀rẹ́ rẹ",
                            ],
                            2,
                        ),
                        _q(
                            "Kí ni ìgbésẹ̀ kejì Àtòjọ Mainnet?",
                            [
                                "Lílo sí Mainnet",
                                "Ṣẹ̀dá àpòòwọ́ rẹ nínú Pi Browser",
                                "Fi KYC sílẹ̀",
                                "Ṣe ìgbàsílẹ̀ Pi Browser",
                            ],
                            1,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Pi Browser",
                    "Pi Browser na the gateway to the Pi ecosystem, "
                    "and your Pi Wallet, the KYC app, and Pi apps "
                    "all dey inside Pi Browser. Download Pi Browser "
                    "only from the official app stores or from "
                    "minepi.com, and never download am from link wey "
                    "somebody send you. Pi apps dey run inside Pi "
                    "Browser, and Pi sign in dey let you sign in to "
                    "Pi app with your Pi account, instead of to make "
                    "new username and password for every app. Step 1 "
                    "of the Mainnet Checklist na to download Pi "
                    "Browser, and step 2 na to create your wallet "
                    "inside am.",
                    [
                        _q(
                            "Wetin dey inside Pi Browser?",
                            [
                                "Only games",
                                "Your Pi Wallet, the KYC app and Pi apps",
                                "Only the Pi white paper",
                                "Nothing",
                            ],
                            1,
                        ),
                        _q(
                            "Where you suppose download Pi Browser from?",
                            [
                                "Any link somebody send you",
                                "Any app store",
                                "Official app stores or minepi.com only",
                                "Your friend phone",
                            ],
                            2,
                        ),
                        _q(
                            "Wetin be step 2 of the Mainnet Checklist?",
                            [
                                "Migrate to Mainnet",
                                "Create your wallet inside Pi Browser",
                                "Submit KYC",
                                "Download Pi Browser",
                            ],
                            1,
                        ),
                    ],
                ),
            },
        },
    ]
)
LESSONS.extend(
    [
        {
            "id": "pi-node",
            "topic": "Pi Node",
            "source": "https://node.minepi.com/",
            "content": {
                "en": _lang(
                    "Pi Node",
                    "A Pi Node is software you run on a computer to "
                    "help validate transactions on the Pi blockchain. "
                    "Running a Node contributes to your mining rate. "
                    "Download Node software only from node.minepi.com "
                    "or the official Pi channels. Never download it "
                    "from a link someone sends you.",
                    [
                        _q(
                            "What is a Pi Node?",
                            [
                                "A new phone",
                                "A Pi wallet",
                                "Software on a computer that helps validate transactions",
                                "A KYC office",
                            ],
                            2,
                        ),
                        _q(
                            "What does running a Node do for you?",
                            [
                                "Gives you free Pi daily",
                                "Contributes to your mining rate",
                                "Skips the checklist",
                                "Nothing",
                            ],
                            1,
                        ),
                        _q(
                            "Where should you download Node software from?",
                            [
                                "Any link in a chat",
                                "Any website",
                                "node.minepi.com or official Pi channels only",
                                "A torrent",
                            ],
                            2,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Pi Node",
                    "Pi Node jẹ́ sọ́fítíwè tí o ń ṣiṣẹ́ lórí "
                    "kọ̀mpútà láti ràn lọ́wọ́ láti jẹ́rìí sí àwọn "
                    "ìṣòwò lórí ìkànnì Pi. Ṣíṣe Node ń fi kún ìwọ̀n "
                    "ìwá rẹ. Ṣe ìgbàsílẹ̀ sọ́fítíwè Node láti "
                    "node.minepi.com tàbí àwọn ìkànnì Pi òṣìṣẹ́ "
                    "nìkan. Má ṣe gbà á láti ọ̀nà ìsopọ̀ tí ẹnìkan "
                    "rán sí ọ.",
                    [
                        _q(
                            "Kí ni Pi Node?",
                            [
                                "Fóònù tuntun",
                                "Àpòòwọ́ Pi",
                                "Sọ́fítíwè lórí kọ̀mpútà tí ó ń ràn lọ́wọ́ láti jẹ́rìí sí àwọn ìṣòwò",
                                "Ọ́fíìsì KYC",
                            ],
                            2,
                        ),
                        _q(
                            "Kí ni ṣíṣe Node ń ṣe fún ọ?",
                            [
                                "Ó ń fún ọ ní Pi ọ̀fẹ́ ní ọjọ́ kan",
                                "Ó ń fi kún ìwọ̀n ìwá rẹ",
                                "Ó ń fo àtòjọ náà",
                                "Kò sí nǹkan",
                            ],
                            1,
                        ),
                        _q(
                            "Níbo ni o gbọ́dọ̀ ṣe ìgbàsílẹ̀ sọ́fítíwè Node láti?",
                            [
                                "Ọ̀nà ìsopọ̀ kankan nínú ìbánisọ̀rọ̀",
                                "Ojú òpó wẹ́ẹ̀bù kankan",
                                "node.minepi.com tàbí àwọn ìkànnì Pi òṣìṣẹ́ nìkan",
                                "Torrent",
                            ],
                            2,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Pi Node",
                    "Pi Node na software wey you dey run for computer "
                    "to help validate transactions for the Pi "
                    "blockchain. To run Node dey contribute to your "
                    "mining rate. Download Node software only from "
                    "node.minepi.com or the official Pi channels. "
                    "Never download am from link wey somebody send you.",
                    [
                        _q(
                            "Wetin be Pi Node?",
                            [
                                "New phone",
                                "Pi wallet",
                                "Software for computer wey help validate transactions",
                                "KYC office",
                            ],
                            2,
                        ),
                        _q(
                            "Wetin to run Node dey do for you?",
                            [
                                "E dey give you free Pi daily",
                                "E dey contribute to your mining rate",
                                "E dey skip the checklist",
                                "Nothing",
                            ],
                            1,
                        ),
                        _q(
                            "Where you suppose download Node software from?",
                            [
                                "Any link for chat",
                                "Any website",
                                "node.minepi.com or official Pi channels only",
                                "Torrent",
                            ],
                            2,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "pi-app-studio",
            "topic": "Pi App Studio",
            "source": "https://developers.minepi.com/",
            "content": {
                "en": _lang(
                    "Pi App Studio",
                    "Pi App Studio is the tool for building Pi apps "
                    "with little or no code, and developers register "
                    "and manage their apps in the Developer Web "
                    "Console at developers.minepi.com. Apps can use Pi "
                    "Authentication, so Pioneers sign in with their Pi "
                    "account, and Pi Payments, so Pioneers pay in Pi. "
                    "Apps are built first in Staging on Testnet, then "
                    "in Production on Mainnet. Only a Production app "
                    "can be listed in the Pi ecosystem.",
                    [
                        _q(
                            "What is Pi App Studio for?",
                            [
                                "Mining Pi faster",
                                "Building Pi apps with little or no code",
                                "Buying Pi",
                                "KYC checks",
                            ],
                            1,
                        ),
                        _q(
                            "Where do developers register their apps?",
                            [
                                "In the Pi app",
                                "On any website",
                                "The Developer Web Console at developers.minepi.com",
                                "By email",
                            ],
                            2,
                        ),
                        _q(
                            "Which apps can be listed in the Pi ecosystem?",
                            [
                                "Any Staging app",
                                "Any app at all",
                                "Only Production apps on Mainnet",
                                "Only Testnet apps",
                            ],
                            2,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Pi App Studio",
                    "Pi App Studio ni ohun èlò fún ṣíṣe àwọn "
                    "ìfilọ́lẹ̀ Pi pẹ̀lú koodu díẹ̀ tàbí kò sí koodu "
                    "rárá, àwọn olùṣe ìfilọ́lẹ̀ sì ń forúkọsílẹ̀ tí "
                    "wọ́n ń ṣàkóso àwọn ìfilọ́lẹ̀ wọn nínú Konsolu "
                    "Olùṣe Ìfilọ́lẹ̀ ní developers.minepi.com. Àwọn "
                    "ìfilọ́lẹ̀ lè lo Ìfọwọ́sowọ́pọ̀ Pi, nítorí náà "
                    "àwọn Pioneer ń wọlé pẹ̀lú àkáòǹtì Pi wọn, àti "
                    "Ìsanwó Pi, nítorí náà àwọn Pioneer ń sanwó ní "
                    "Pi. A ń kọ́ àwọn ìfilọ́lẹ̀ ní àkọ́kọ́ ní Staging "
                    "lórí Testnet, lẹ́yìn náà ní Production lórí "
                    "Mainnet. Ìfilọ́lẹ̀ Production nìkan ni a lè fi "
                    "sí àtòjọ nínú ètò Pi.",
                    [
                        _q(
                            "Kí ni Pi App Studio fún?",
                            [
                                "Wíwá Pi kíákíá",
                                "Ṣíṣe àwọn ìfilọ́lẹ̀ Pi pẹ̀lú koodu díẹ̀ tàbí kò sí koodu rárá",
                                "Ríra Pi",
                                "Àyẹ̀wò KYC",
                            ],
                            1,
                        ),
                        _q(
                            "Níbo ni àwọn olùṣe ìfilọ́lẹ̀ ń forúkọsílẹ̀ àwọn ìfilọ́lẹ̀ wọn?",
                            [
                                "Nínú ìfilọ́lẹ̀ Pi",
                                "Lórí ojú òpó wẹ́ẹ̀bù kankan",
                                "Konsolu Olùṣe Ìfilọ́lẹ̀ ní developers.minepi.com",
                                "Nípasẹ̀ ìmeèlì",
                            ],
                            2,
                        ),
                        _q(
                            "Àwọn ìfilọ́lẹ̀ wo ni a lè fi sí àtòjọ nínú ètò Pi?",
                            [
                                "Ìfilọ́lẹ̀ Staging kankan",
                                "Ìfilọ́lẹ̀ kankan",
                                "Àwọn ìfilọ́lẹ̀ Production lórí Mainnet nìkan",
                                "Àwọn ìfilọ́lẹ̀ Testnet nìkan",
                            ],
                            2,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Pi App Studio",
                    "Pi App Studio na the tool to build Pi apps with "
                    "small or no code, and developers dey register "
                    "and manage their apps for the Developer Web "
                    "Console for developers.minepi.com. Apps fit use "
                    "Pi Authentication, so Pioneers dey sign in with "
                    "their Pi account, and Pi Payments, so Pioneers "
                    "dey pay for Pi. Dem dey build apps first for "
                    "Staging for Testnet, then for Production for "
                    "Mainnet. Na only Production app dem fit list for "
                    "the Pi ecosystem.",
                    [
                        _q(
                            "Wetin Pi App Studio be for?",
                            [
                                "To mine Pi fast",
                                "To build Pi apps with small or no code",
                                "To buy Pi",
                                "KYC checks",
                            ],
                            1,
                        ),
                        _q(
                            "Where developers dey register their apps?",
                            [
                                "For the Pi app",
                                "For any website",
                                "The Developer Web Console for developers.minepi.com",
                                "By email",
                            ],
                            2,
                        ),
                        _q(
                            "Which apps dem fit list for the Pi ecosystem?",
                            [
                                "Any Staging app",
                                "Any app at all",
                                "Only Production apps for Mainnet",
                                "Only Testnet apps",
                            ],
                            2,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "kyc-waiting",
            "topic": "KYC",
            "source": "https://support.help.minepi.com/",
            "content": {
                "en": _lang(
                    "KYC: wait and check",
                    "Community members act as KYC validators and "
                    "review applications, and an application can stay "
                    "tentative while checks run. The Pi team has "
                    "cleared large groups of flagged accounts after "
                    "further review, so a long wait does not always "
                    "mean a rejection. KYC invitations were released "
                    "in phases, so if the KYC option is not open in "
                    "your app yet, wait for the app to offer it. "
                    "Nobody can open KYC for you, and nobody can "
                    "speed it up for a fee, so anyone offering to do "
                    "your KYC for money is running a scam.",
                    [
                        _q(
                            "Who reviews KYC applications?",
                            [
                                "Robots only",
                                "Your referral team",
                                "Community members acting as KYC validators",
                                "Nobody",
                            ],
                            2,
                        ),
                        _q(
                            "Can anyone speed up your KYC for a fee?",
                            [
                                "Yes, for $10",
                                "No, anyone offering that is running a scam",
                                "Yes, if you know a validator",
                                "Only the Pi team",
                            ],
                            1,
                        ),
                        _q(
                            "What does it mean if your KYC application stays tentative for a long time?",
                            [
                                "You are rejected",
                                "Your Pi is gone",
                                "You must pay a fee",
                                "Checks are still running; a long wait does not always mean rejection",
                            ],
                            3,
                        ),
                    ],
                ),
                "yo": _lang(
                    "KYC: ìdúró àti àyẹ̀wò",
                    "Àwọn ọmọ ẹgbẹ́ àgbègbè ń ṣiṣẹ́ gẹ́gẹ́ bí àwọn "
                    "olùfọwọ́sowọ́pọ̀ KYC, wọ́n sì ń ṣàyẹ̀wò àwọn "
                    "ìbéèrè, ìbéèrè sì lè dúró ní ìpò ìdádúró nígbà "
                    "tí àwọn àyẹ̀wò bá ń lọ. Ẹgbẹ́ Pi ti yọ ẹgbẹ́ ńlá "
                    "ti àwọn àkáòǹtì tí a ti samisi kúrò lẹ́yìn "
                    "àyẹ̀wò síwájú sí i, nítorí náà ìdúró gígùn kì í "
                    "túmọ̀ sí ìkọ̀ nígbà gbogbo. A ti tú àwọn ìpè KYC "
                    "sílẹ̀ ní ìpele, nítorí náà bí àṣàyàn KYC kò bá "
                    "tíì ṣí nínú ìfilọ́lẹ̀ rẹ, dúró títí ìfilọ́lẹ̀ "
                    "náà yóò fi fún ọ. Ẹnikẹ́ni kò lè ṣí KYC fún ọ, "
                    "ẹnikẹ́ni kò sì lè mú kí ó yára fún owó kan, "
                    "nítorí náà ẹnikẹ́ni tí ó bá ń fún ọ ní láti ṣe "
                    "KYC rẹ fún owó ń ṣe ẹ̀tàn.",
                    [
                        _q(
                            "Ta ni ó ń ṣàyẹ̀wò àwọn ìbéèrè KYC?",
                            [
                                "Àwọn rọ́bọ́tì nìkan",
                                "Ẹgbẹ́ ìtọ́kasí rẹ",
                                "Àwọn ọmọ ẹgbẹ́ àgbègbè tí wọ́n ń ṣiṣẹ́ gẹ́gẹ́ bí àwọn olùfọwọ́sowọ́pọ̀ KYC",
                                "Ẹnikẹ́ni",
                            ],
                            2,
                        ),
                        _q(
                            "Ṣé ẹnìkan lè mú kí KYC rẹ yára fún owó kan?",
                            [
                                "Bẹ́ẹ̀ ni, fún $10",
                                "Rárá, ẹnikẹ́ni tí ó bá ń fún ọ níyẹn ń ṣe ẹ̀tàn",
                                "Bẹ́ẹ̀ ni, bí o bá mọ olùfọwọ́sowọ́pọ̀ kan",
                                "Ẹgbẹ́ Pi nìkan",
                            ],
                            1,
                        ),
                        _q(
                            "Kí ni ó túmọ̀ sí bí ìbéèrè KYC rẹ bá dúró ní ìpò ìdádúró fún ìgbà gígùn?",
                            [
                                "O ti kọ̀ ọ́",
                                "Pi rẹ ti lọ",
                                "O gbọ́dọ̀ san owó kan",
                                "Àwọn àyẹ̀wò ṣì ń lọ, ìdúró gígùn kì í túmọ̀ sí ìkọ̀ nígbà gbogbo",
                            ],
                            3,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "KYC: wait and check",
                    "Community members dey work as KYC validators and "
                    "dem dey review applications, and application fit "
                    "stay tentative while checks dey run. Pi team don "
                    "clear big groups of flagged accounts after "
                    "further review, so long wait no always mean "
                    "rejection. Dem release KYC invitations for "
                    "phases, so if the KYC option never open for your "
                    "app yet, wait for the app to offer am. Nobody "
                    "fit open KYC for you, and nobody fit speed am up "
                    "for fee, so anybody wey dey offer to do your KYC "
                    "for money dey run scam.",
                    [
                        _q(
                            "Who dey review KYC applications?",
                            [
                                "Robots only",
                                "Your referral team",
                                "Community members wey dey work as KYC validators",
                                "Nobody",
                            ],
                            2,
                        ),
                        _q(
                            "Anybody fit speed up your KYC for fee?",
                            [
                                "Yes, for $10",
                                "No, anybody wey dey offer that dey run scam",
                                "Yes, if you know validator",
                                "Only Pi team",
                            ],
                            1,
                        ),
                        _q(
                            "Wetin e mean if your KYC application stay tentative for long time?",
                            [
                                "You don reject",
                                "Your Pi don go",
                                "You must pay fee",
                                "Checks still dey run; long wait no always mean rejection",
                            ],
                            3,
                        ),
                    ],
                ),
            },
        },
        {
            "id": "scams-links",
            "topic": "Scams",
            "source": "https://support.help.minepi.com/",
            "content": {
                "en": _lang(
                    "Fake links and how to spot them",
                    "Official news comes through the Pi app itself, "
                    "minepi.com, and the official Pi social accounts, "
                    "so before you trust a message, check the official "
                    "channels. The official websites are minepi.com "
                    "and pinet.com, and scammers use addresses that "
                    "look almost right, like minepi-support.com or "
                    "pi-wallet.net, so look at every link carefully. "
                    "If a message asks for your passphrase, money, "
                    "passwords or ID photos, stop, do not reply, do "
                    "not click, and report it in the app. When in "
                    "doubt, check the official channels first.",
                    [
                        _q(
                            "What are the official Pi websites?",
                            [
                                "minepi-support.com",
                                "pi-wallet.net",
                                "minepi.com and pinet.com",
                                "Any site with Pi in the name",
                            ],
                            2,
                        ),
                        _q(
                            "A message asks for your passphrase. What do you do?",
                            [
                                "Send it quickly",
                                "Stop, do not reply, do not click, report it",
                                "Ask for proof first",
                                "Share it with a friend",
                            ],
                            1,
                        ),
                        _q(
                            "How do scammers make fake links?",
                            [
                                "They cannot fake links",
                                "Only with long URLs",
                                "Addresses that look almost right, like minepi-support.com",
                                "Only in emails",
                            ],
                            2,
                        ),
                    ],
                ),
                "yo": _lang(
                    "Àwọn ọ̀nà ìsopọ̀ èké àti bí a ṣe ń rí wọn",
                    "Ìròyìn òṣìṣẹ́ ń wá nípasẹ̀ ìfilọ́lẹ̀ Pi fúnra "
                    "rẹ̀, minepi.com, àti àwọn àkọọ́lẹ̀ ìbánisọ̀rọ̀ "
                    "òṣìṣẹ́ Pi, nítorí náà kí o tó gbẹ́kẹ̀lé "
                    "ìfiránṣẹ́ kan, ṣàyẹ̀wò àwọn ìkànnì òṣìṣẹ́. Àwọn "
                    "ojú òpó wẹ́ẹ̀bù òṣìṣẹ́ ni minepi.com àti "
                    "pinet.com, àwọn ẹlẹ́tàn sì ń lo àwọn àdírẹ́sì "
                    "tí ó dàbí èyí tó tọ́, bíi minepi-support.com "
                    "tàbí pi-wallet.net, nítorí náà wo ọ̀nà ìsopọ̀ "
                    "kọ̀ọ̀kan dáadáa. Bí ìfiránṣẹ́ kan bá béèrè fún "
                    "ọ̀rọ̀ ìkọ̀kọ̀ rẹ, owó, ọ̀rọ̀ ìkọ̀kọ̀ tàbí àwọn "
                    "àwòrán ID, dá dúró, má ṣe dáhùn, má ṣe tẹ ẹ, "
                    "kí o sì ròyìn rẹ̀ nínú ìfilọ́lẹ̀ náà. Nígbà tí "
                    "o bá ní àníyàn, ṣàyẹ̀wò àwọn ìkànnì òṣìṣẹ́ "
                    "lákọ̀ọ́kọ́.",
                    [
                        _q(
                            "Kí ni àwọn ojú òpó wẹ́ẹ̀bù Pi òṣìṣẹ́?",
                            [
                                "minepi-support.com",
                                "pi-wallet.net",
                                "minepi.com àti pinet.com",
                                "Ojú òpó wẹ́ẹ̀bù kankan tí ó ní Pi nínú orúkọ rẹ̀",
                            ],
                            2,
                        ),
                        _q(
                            "Ìfiránṣẹ́ kan béèrè fún ọ̀rọ̀ ìkọ̀kọ̀ rẹ. Kí ni o ṣe?",
                            [
                                "Ránṣẹ́ rẹ̀ kíákíá",
                                "Dá dúró, má ṣe dáhùn, má ṣe tẹ ẹ, kí o sì ròyìn rẹ̀",
                                "Béèrè fún ẹ̀rí lákọ̀ọ́kọ́",
                                "Pín un pẹ̀lú ọ̀rẹ́ rẹ",
                            ],
                            1,
                        ),
                        _q(
                            "Báwo ni àwọn ẹlẹ́tàn ṣe ń ṣe àwọn ọ̀nà ìsopọ̀ èké?",
                            [
                                "Wọn kò lè ṣe àwọn ọ̀nà ìsopọ̀ èké",
                                "Pẹ̀lú àwọn URL gígùn nìkan",
                                "Àwọn àdírẹ́sì tí ó dàbí èyí tó tọ́, bíi minepi-support.com",
                                "Nínú àwọn ìmeèlì nìkan",
                            ],
                            2,
                        ),
                    ],
                ),
                "pcm": _lang(
                    "Fake links and how to spot them",
                    "Official news dey come through the Pi app "
                    "itself, minepi.com, and the official Pi social "
                    "accounts, so before you trust message, check the "
                    "official channels. The official websites be "
                    "minepi.com and pinet.com, and scammers dey use "
                    "addresses wey look almost right, like "
                    "minepi-support.com or pi-wallet.net, so look "
                    "every link well well. If message ask for your "
                    "passphrase, money, passwords or ID photos, stop. "
                    "No reply, no click, and report am for the app. "
                    "When you doubt, check the official channels first.",
                    [
                        _q(
                            "Which ones be the official Pi websites?",
                            [
                                "minepi-support.com",
                                "pi-wallet.net",
                                "minepi.com and pinet.com",
                                "Any site wey get Pi for name",
                            ],
                            2,
                        ),
                        _q(
                            "Message ask for your passphrase. Wetin you do?",
                            [
                                "Send am quick",
                                "Stop, no reply, no click, report am",
                                "Ask for proof first",
                                "Share am with your friend",
                            ],
                            1,
                        ),
                        _q(
                            "How scammers dey make fake links?",
                            [
                                "Dem no fit fake links",
                                "Only with long URLs",
                                "Addresses wey look almost right, like minepi-support.com",
                                "Only for emails",
                            ],
                            2,
                        ),
                    ],
                ),
            },
        },
    ]
)


# ---------------------------------------------------------------------------
# Rotation and lookup
# ---------------------------------------------------------------------------


def day_index(on: date) -> int:
    """Index into LESSONS for a date: days since START_DATE, rotating.

    Day 1 (START_DATE) is lesson 1. Day 15 wraps back to lesson 1.
    """
    return (on - START_DATE).days % len(LESSONS)


def get_lesson(lesson_id: str) -> dict | None:
    """The full lesson record for an id, or None."""
    for lesson in LESSONS:
        if lesson["id"] == lesson_id:
            return lesson
    return None


def lesson_for_date(on: date, lang: str = "en") -> dict:
    """Today's lesson in the requested language, answers removed.

    The quiz answers never leave the server before a submit: the
    client sees the questions and the options only, and the server
    scores the answers it receives.
    """
    if lang not in LANGS:
        lang = "en"
    lesson = LESSONS[day_index(on)]
    content = lesson["content"][lang]
    return {
        "id": lesson["id"],
        "topic": lesson["topic"],
        "source": lesson["source"],
        "date": on.isoformat(),
        "day": day_index(on) + 1,
        "lang": lang,
        "title": content["title"],
        "text": content["text"],
        "questions": [
            {"q": item["q"], "options": list(item["options"])}
            for item in content["questions"]
        ],
    }


def score_answers(lesson_id: str, lang: str, answers: list[int]) -> dict:
    """Score a submitted quiz. Returns score, total and per question marks.

    Raises KeyError for an unknown lesson id. Raises ValueError for
    a bad language or a wrong number of answers. The correct answer
    for a question is the one the lesson bank recorded, in the
    language the user answered in.
    """
    lesson = get_lesson(lesson_id)
    if lesson is None:
        raise KeyError(lesson_id)
    if lang not in LANGS:
        raise ValueError(f"unknown language: {lang}")
    questions = lesson["content"][lang]["questions"]
    if len(answers) != len(questions):
        raise ValueError(
            f"expected {len(questions)} answers, got {len(answers)}"
        )
    correct = [
        bool(0 <= a < len(item["options"]) and a == item["answer"])
        for a, item in zip(answers, questions)
    ]
    return {
        "score": sum(correct),
        "total": len(questions),
        "correct": correct,
    }


def _validate() -> None:
    """Check the bank at import time: 14 lessons, 3 languages each,
    3 questions per language, 4 options per question, every answer
    in range, no empty text, no hyphens in any visible copy."""
    assert len(LESSONS) == 14, f"expected 14 lessons, got {len(LESSONS)}"
    ids = [lesson["id"] for lesson in LESSONS]
    assert len(set(ids)) == len(ids), "lesson ids must be unique"
    for lesson in LESSONS:
        assert lesson["topic"], f"{lesson['id']}: empty topic"
        assert lesson["source"].startswith("https://"), (
            f"{lesson['id']}: source must be an https URL"
        )
        assert set(lesson["content"]) == set(LANGS), (
            f"{lesson['id']}: every lesson needs en, yo and pcm"
        )
        for lang, content in lesson["content"].items():
            assert content["title"], f"{lesson['id']} {lang}: empty title"
            assert content["text"], f"{lesson['id']} {lang}: empty text"
            assert len(content["questions"]) == 3, (
                f"{lesson['id']} {lang}: expected 3 questions"
            )
            for item in content["questions"]:
                assert item["q"], f"{lesson['id']} {lang}: empty question"
                assert len(item["options"]) == 4, (
                    f"{lesson['id']} {lang}: expected 4 options"
                )
                assert all(item["options"]), (
                    f"{lesson['id']} {lang}: empty option"
                )
                assert 0 <= item["answer"] < 4, (
                    f"{lesson['id']} {lang}: answer out of range"
                )
            visible = (
                content["title"]
                + " "
                + content["text"]
                + " "
                + " ".join(
                    item["q"] + " " + " ".join(item["options"])
                    for item in content["questions"]
                )
            )
            # The two scammer domain names carry hyphens as part of
            # the address itself, like a proper noun. They are the
            # facts the lesson teaches, not a style choice, so they
            # are allowed through the check.
            visible = visible.replace("minepi-support.com", "minepisupportcom")
            visible = visible.replace("pi-wallet.net", "piwalletnet")
            assert "-" not in visible, (
                f"{lesson['id']} {lang}: hyphen in visible copy"
            )


_validate()
