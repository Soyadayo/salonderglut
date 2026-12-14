"""Writes every page of the Salon der Glut site from the copy below (CONTENT.md is the approved source).

    python build.py

The output is plain HTML (index.html, localization/, games/, stella/, ..., en/..., de/...). You can edit
the HTML by hand, but the next run overwrites it, so put lasting changes here. Web-sized images go to
images/web/ (1280 px wide).
"""
import hashlib
import html
import os
import nrw_pages

from PIL import Image

ROOT = os.path.dirname(os.path.abspath(__file__))
YOUTUBE = "https://www.youtube.com/channel/UCJVWJr2p7W69XMKOHQjBb0g"
MAIL = "haustacorari@gmail.com"
ITCH = "https://haus-tacorari.itch.io"
REDBUBBLE = "https://www.redbubble.com/de/people/haustacorari/shop"
KOFI = "https://ko-fi.com/haustacorari"
LINKS = [  # footer, after YouTube
    ("X", "https://x.com/Haustacorari"),
    ("Instagram", "https://www.instagram.com/haustacorari0018/"),
    ("itch.io", ITCH),
    ("Ko-fi", KOFI),
    ("Redbubble", REDBUBBLE),
]
UPDATED = "2026-11-14"
BIZ_UPDATED = "2026-12-13"  # the business pages (home, localization, institutions, games, web)
SITE = "https://www.salonderglut.de/"
e = html.escape

LANGS = ("ja", "en", "de")
PREFIX = {"ja": "", "en": "en/", "de": "de/"}
PAGES = ["home", "localization", "institutions", "games", "web", "about",
         "stella", "oribe", "tsukumogami", "privacy", "impressum"]
PATH = {"home": "", "localization": "localization/", "institutions": "institutions/", "games": "games/", "web": "web/",
        "stella": "stella/", "oribe": "oribe/", "tsukumogami": "tsukumogami/", "about": "about/",
        "privacy": "privacy/", "impressum": "impressum/"}
# The game pages have no German version yet (spec, stage 1): German links to them go to the English page.
AVAIL = {"stella": ("ja", "en"), "oribe": ("ja", "en"), "tsukumogami": ("ja", "en")}
NAV = ("localization", "institutions", "games", "web", "about")
PARENT = {"stella": "games", "oribe": "games", "tsukumogami": "games", "nrw_museums": "web"}
# The NRW museum map is kept off the public site until Soya decides to publish it. True builds it again.
PUBLISH_NRW = False
if PUBLISH_NRW:
    PAGES.append("nrw_museums")
PATH["nrw_museums"] = "web/nrw-museums/"
TODO = "<!-- TODO 本文 -->"  # draft copy: Soya writes the final text


def avail(page):
    return AVAIL.get(page, LANGS)


UI = {
    "ja": {"prompt": "プロンプト",
           "nav": {"localization": "ゲームの日本語化", "institutions": "文化施設のためのゲーム", "games": "制作中のゲーム",
                   "web": "ウェブサービス", "about": "作者"},
           "skip": "本文へ", "go": "このゲームを見てみる", "verdict": ["改善の余地、", "大いにあり"], "dev": "開発中",
           "channel_text": "制作記録は YouTube で、火・金・日に、ゲームのニュースは水・土に出しています。", "channel_button": "YouTube で制作記録を見る",
           "privacy": "プライバシーポリシー", "ai": "AI",
           "shop_text": "Haus Tacorari のシャツを、Redbubble で売っています。", "shop_button": "Redbubble でシャツを見る",
           "support_text": "ゲームづくりを続けるための支援を、Ko-fi にてお願いします。", "support_button": "Ko-fi で応援する"},
    "en": {"prompt": "Prompt",
           "nav": {"localization": "Game localization", "institutions": "Games for institutions", "games": "Games in progress",
                   "web": "Web services", "about": "About"},
           "skip": "Skip to content", "go": "Take a look at this game", "verdict": ["Plenty of room", "to improve"], "dev": "In development",
           "channel_text": "New devlog episodes go up on YouTube on Tuesdays, Fridays and Sundays, and game news on Wednesdays and Saturdays.",
           "channel_button": "Watch the devlog on YouTube", "privacy": "Privacy Policy", "ai": "AI",
           "shop_text": "Haus Tacorari shirts are for sale on Redbubble.", "shop_button": "See the shirts on Redbubble",
           "support_text": "To help me keep making these games, please support them on Ko-fi.", "support_button": "Support on Ko-fi"},
    # German UI: draft (TODO 本文), headings provisional until Soya decides
    "de": {"prompt": "Prompt",
           "nav": {"localization": "Spiele-Lokalisierung", "institutions": "Spiele für Institutionen", "games": "Spiele in Arbeit",
                   "web": "Webdienste", "about": "Über mich"},
           "skip": "Zum Inhalt", "go": "Das Spiel ansehen", "verdict": ["Noch viel Luft", "nach oben"], "dev": "In Entwicklung",
           "channel_text": "Das Devlog läuft auf YouTube, auf Japanisch. Neue Folgen erscheinen dienstags, freitags und sonntags, Spielnachrichten mittwochs und samstags.",
           "channel_button": "Devlog auf YouTube ansehen", "privacy": "Datenschutz", "ai": "KI",
           "shop_text": "Shirts von Haus Tacorari gibt es bei Redbubble.", "shop_button": "Shirts bei Redbubble ansehen",
           "support_text": "Damit ich weiter an den Spielen arbeiten kann, bitte ich um Unterstützung auf Ko-fi.", "support_button": "Auf Ko-fi unterstützen"},
}

GAMES = {
    "stella": {
        "pixel": False,
        "header": "stella_00_hero.jpg",
        "grid": ["stella_02_burning-village.jpg", "stella_03_battle.jpg", "stella_04_four-legs.jpg", "stella_01_title.jpg"],
        "ja": {
            "title": "ステラは狼である。", "kind": "タクティクス / PC(開発中)", "line": "村は燃えていた。",
            "caption": "自分の生んだ子のみが仲間として戦う狼の母を主人公にしたタクティクスゲーム。",
            "where": "タクティクス / PC",
            "home_caption": "狼の母が、狩った獣を食べて子を産む。",
            "grid_captions": ["燃える村。物語の最初の場面", "戦闘。母の一手ごとに群れの命運が動く", "四つ足で駆け出すステラ", "タイトル画面"],
            "body": ["人の村を追われた狼の母、ステラ。狩った獣を食べ、その獣の姿を受け継いだ子を産みながら、群れを率いて厳しい戦いを生き延びて行く。"],
            "points": [("食べた獣が、子の姿に反映される", "熊を食べれば熊の毛の子が、亀を食べれば甲羅を持った子が生まれる。"),
                       ("母が倒れたら、群れの運命が絶たれる。", "子を前に出すか、自分が盾になるか。一手ごとに選ぶ。"),
                       ("物語と曲は作り手のもの", "物語の文章は作り手が書いています。地面の質感やモデルの一部に生成 AI を使っており、どこまでが AI かは制作記録の第6回で公開しています。")],
        },
        "en": {
            "title": "Stella Is a Wolf", "kind": "Tactics / PC, in development", "line": "The village was burning.",
            "caption": "A tactics game about a wolf mother whose only allies in battle are the children she bears.",
            "where": "Tactics / PC",
            "home_caption": "A wolf mother eats what she hunts, and her children are born from it.",
            "grid_captions": ["The burning village, where the story opens", "Battle. Every move the mother makes decides the pack", "Stella breaking into a run on four legs", "The title screen"],
            "body": ["Stella is a wolf mother driven out of a human village. She eats what she hunts, and her children are born in the shape of those animals. With them she leads her pack through one hard fight after another, and survives."],
            "points": [("What she eats shows up in her children", "Eat a bear and the pup grows a bear's coat. Eat a turtle and it is born with a shell."),
                       ("If the mother falls, the pack's fate is sealed.", "Send a child ahead, or stand in front yourself. You decide every turn."),
                       ("The story and the music are mine", "I write the story text myself. Some ground textures and models started as AI output; episode 6 of the devlog lists exactly which.")],
        },
    },
    "oribe": {
        "pixel": True,
        "header": "oribe_01_opening.jpg",
        "grid": ["oribe_03_stack.jpg", "oribe_02_battle.jpg", "oribe_04_map.jpg"],
        # 紹介動画。YouTube を埋め込むと外部から読み込むことになる(プライバシーの説明と食い違う)ので、表紙の画像を置いて YouTube へリンクする
        "video": {"ja": ("https://youtube.com/shorts/p1YwE49wQTA", "oribe_trailer_ja.jpg"),
                  "en": ("https://youtube.com/shorts/3meQYgCKGvo", "oribe_trailer_en.jpg")},
        "ja": {
            "title": "猫と織部", "kind": "itch.io で公開中。YouTube Playables 向けにも開発中", "line": "日本各地にある焼き物の器を積む。崩れたら終わり。",
            "status": "itch.io で公開中", "play": "itch.io で遊ぶ", "play_url": ITCH + "/cats-and-oribe",
            "caption": "ある日、遊戯の神の声が響き、世界中の生き物は石になった。",
            "where": "YouTube Playables",
            "home_caption": "器を積んで崩すと、猫が生まれる。",
            "video_caption": "紹介動画(31秒、YouTube で開きます)",
            "grid_captions": ["棚に器を積む。積まれ方、そして崩れ方の形によって違う猫が生まれる", "うまれた猫を連れて戦う選ばれた者どうしで勝負をする", "章を終えると、石になり色を失っていた国に色が戻る"],
            "body": ["織部焼の窯がある里の弟子が、窯場に残った器を積み、崩す。その崩れ方から、ケットシー(猫)が一匹生まれます。猫たちを連れて、石の世界でそれを救うべく選ばれた者どうしの勝負を、12の章をかけて勝ち抜いていきます。"],
            "points": [("積んで、崩れて、生まれる", "落ちてくる器を棚にどう乗せるか。崩れた形から、どんな猫が生まれるかが決まる。"),
                       ("一局は2〜3分", "いちいちセーブをしなくても、閉じたところの続きから遊べる。"),
                       ("歪みを美しいとする文化", "灰色の世界に最初に戻ってくる色は、織部の緑。")],
        },
        "en": {
            "title": "Cats and Oribe", "kind": "Out now on itch.io. Also in development for YouTube Playables", "line": "Stack pottery from kilns all over Japan. When it falls, it's over.",
            "status": "Out now on itch.io", "play": "Play on itch.io", "play_url": ITCH + "/cats-and-oribe",
            "caption": "One day the god of games spoke, and every living thing in the world turned to stone.",
            "where": "YouTube Playables",
            "home_caption": "Stack pottery until it falls, and a cat is born from the wreck.",
            "video_caption": "Trailer, 31 seconds (opens on YouTube)",
            "grid_captions": ["Bowls on the shelf. How they are stacked, and the shape they fall into, decide which cat is born", "The cats you raise fight beside you in contests between the chosen", "Finish a chapter and colour returns to a land that had turned to grey stone"],
            "body": ["In a village of Oribe potters, an apprentice stacks the bowls left in the kiln yard until they fall. A cat spirit is born from the way they break. With a band of cats, the apprentice works through twelve chapters of contests between those chosen to save the stone world."],
            "points": [("Stack it, watch it fall, meet a cat", "How the pieces land on the shelf, and how they fall, decides which cat you get."),
                       ("Two or three minutes a round", "No need to save. Close it whenever you like and it picks up where you left off."),
                       ("A culture that finds the crooked beautiful", "Oribe ware treats warped shapes as beautiful. The first colour to return to the grey world is Oribe green.")],
        },
    },
    "tsukumogami": {
        "pixel": False,
        "header": "tsukumogami_01_board.jpg",
        "grid": ["tsukumogami_02_melody.jpg", "tsukumogami_03_rows.jpg"],
        "ja": {
            "title": "付喪神の盤", "kind": "音を生む駒を配置して音楽をつくるシーケンサー盤(開発中)", "line": "駒を置けば、割り当てられた音が鳴る。",
            "caption": "古道具の妖怪が駒のモチーフ、16列×6行の盤で音楽になる。",
            "where": "付喪神が音楽をうむ盤",
            "home_caption": "古道具の妖怪を盤に置くと、音楽が鳴りだす。",
            "grid_captions": ["旋律の行。音の高さが駒の浮く高さになる", "行ごとに音とつまみを持つ6行の盤"],
            "body": ["古い道具に宿る妖怪、付喪神。下駄、茶碗、石臼、提灯、箸の駒を、16列×6行の木の盤に置くと、その場で音が鳴ります。",
                     "旋律の行では、音の高さが駒の浮く高さになります。盤を横から回して見ると、メロディーがそのまま立体の線になって見えます。"],
            "points": [("置けば鳴る", "説明を読まなくても、駒を置いた瞬間から音楽になる。"),
                       ("音を自分で作る", "録った音や短いフレーズを工房で作り、盤の行に割り振る。"),
                       ("遊びながら学ぶ", "同じ盤で、リズムと和音の仕組みを体で覚える。")],
        },
        "en": {
            "title": "Tsukumogami Board", "kind": "A sequencer board where you place sound-making pieces to build music, in development", "line": "Put a piece down and its sound plays.",
            "caption": "Old household spirits are the pieces. On a 16 by 6 board, they turn into music.",
            "where": "A board where tsukumogami make music",
            "home_caption": "Place old household spirits on a wooden board and they start to play.",
            "grid_captions": ["A melody row. Pitch is how high a piece floats", "Six rows, each with its own sound and knobs"],
            "body": ["Tsukumogami are the spirits that move into old household things. Here they are pieces: a geta sandal, a tea bowl, a millstone, a paper lantern, a pair of chopsticks. Put one on the 16 by 6 wooden board and it plays.",
                     "On the melody rows, pitch is how high a piece floats. Turn the board on its side and the tune is right there, a line drawn in the air."],
            "points": [("Place it and it plays", "No manual needed. Music starts with the first piece."),
                       ("Make your own sounds", "Record a sound or build a short phrase in the workshop, then give it to a row."),
                       ("Learn while you play", "The same board teaches how rhythm and chords work.")],
        },
    },
}

# German: only what the game cards (/de/games/, home) and /de/about/ need. Titles stay English. Draft (TODO 本文).
GAMES["stella"]["de"] = {
    "title": "Stella Is a Wolf", "where": "Taktikspiel / PC",
    "caption": "Ein Taktikspiel um eine Wolfsmutter, an deren Seite nur ihre eigenen Jungen kämpfen.",
    "home_caption": "Eine Wolfsmutter frisst, was sie erlegt. Ihre Jungen tragen die Züge der Beute.",
    "grid_captions": ["Das brennende Dorf, mit dem die Geschichte beginnt"],
}
GAMES["oribe"]["de"] = {
    "title": "Cats and Oribe", "where": "YouTube Playables", "status": "Jetzt auf itch.io",
    "play": "Auf itch.io spielen", "play_url": ITCH + "/cats-and-oribe",
    "caption": "Eines Tages sprach der Gott der Spiele, und alles Lebendige auf der Welt wurde zu Stein.",
    "home_caption": "Stapeln Sie Keramik, bis alles fällt. Aus den Scherben wird eine Katze.",
    "grid_captions": ["Schalen auf dem Regal. Wie sie gestapelt sind und wie sie fallen, entscheidet, welche Katze entsteht"],
}
GAMES["tsukumogami"]["de"] = {
    "title": "Tsukumogami Board", "where": "Ein Brett, auf dem Tsukumogami Musik machen",
    "caption": "Alte Hausgeister sind die Spielsteine. Auf einem Brett mit 16 mal 6 Feldern wird aus ihnen Musik.",
    "home_caption": "Setzen Sie alte Hausgeister auf ein Holzbrett, und sie fangen an zu spielen.",
    "grid_captions": ["Eine Melodiezeile. Die Tonhöhe ist die Höhe, in der ein Stein schwebt"],
}

# /games/ (the old home page, moved here as it was)
HOME = {
    "ja": {"title": "制作中のゲーム", "line": "ゲームを三つ、作っている。",
           "reply": "三つとも開発中です。AI にどう頼み、何を自分の手でやっているかを、YouTube で記録しています。",
           "studio": "ゲーム制作: Haus Tacorari"},
    "en": {"title": "Games in progress", "line": "I am making three games.",
           "reply": "All three are in development. I film how they get made: the prompts I give the AI, and the parts I still do by hand.",
           "studio": "Games by Haus Tacorari"},
    "de": {"title": "Spiele in Arbeit", "line": "Ich arbeite an drei Spielen.",
           "reply": "Alle drei sind noch in Entwicklung. Auf YouTube zeige ich, was ich der KI auftrage und was ich weiterhin von Hand mache.",
           "studio": "Spiele von Haus Tacorari",
           "note": "Die Seiten zu den einzelnen Spielen gibt es bisher auf Englisch und Japanisch."},
}

# The business description as registered (Gewerbeanmeldung). German in every language version (spec).
# The four phrases the site's four businesses point to carry data-service, for the stage 3 animation.
GEWERBE = ('<span data-service="web">Erbringung von IT-Dienstleistungen</span> und KI-Datenanalyse, Design und Vertrieb von '
           'Kunsthandwerk (Keramik) und Merchandising; <span data-service="institutions">Produktion von digitalem Content</span> '
           '<span data-service="games">(Games/Video)</span>; Projektmanagement und Kommunikation im Bereich Modedesign sowie '
           'Erbringung von künstlerischen Leistungen (bildende Kunst/Musik) und '
           '<span data-service="localization">Sprachdienstleistungen</span>.')

# Home (/). Draft copy throughout (TODO 本文). The translation of GEWERBE comes from Soya; these are placeholders.
SITE_HOME = {
    "ja": {"title": "Haus Tacorari | Salon der Glut", "meta": "業務内容",
           "desc": "ドイツに住む Haus Tacorari の事業サイト。英語とドイツ語のゲームの日本語化、美術館や劇場のためのブラウザゲーム、自作のゲーム、ウェブサービス。このサイトにのっている事業以外では、AI関連会社でAI言語分析師として働いた経験から、他にフリーランスでAI関連の仕事をうけたり、実家の焼き物屋の仕事を時々日本に帰りながら遠隔でやったり、また本来の専門である美術活動も精力的にやっている。",
           "trans": "IT サービスと AI によるデータ分析。工芸品(陶磁器)とグッズのデザインと販売。デジタルコンテンツ(ゲーム、映像)の制作。ファッションデザインの分野でのプロジェクト管理とコミュニケーション。美術と音楽の芸術活動、そして言語サービス。",
           "services_title": "していること", "games_title": "制作中のゲーム", "games_all": "ゲームの紹介をすべて見る",
           "contact_title": "連絡先", "contact": "ゲームの日本語化のご相談や、美術館、劇場などの施設からのご依頼は、こちらのメールへどうぞ。",
           "elsewhere_title": "ほかの場所で", "studio": "Haus Tacorari"},
    "en": {"title": "Haus Tacorari | Salon der Glut", "meta": "Business activities",
           "desc": "Haus Tacorari, based in Germany. Japanese localization for games made in English or German, browser games for museums and theatres, my own games, and web tools. Outside what this site covers, I take on freelance AI work, drawing on my time as an AI language analyst at an AI company. I also run work for my family's pottery remotely, going back to Japan now and then. And I keep working hard as an artist, which is my original field.",
           "trans": "IT services and AI data analysis; design and sale of crafts (ceramics) and merchandise; production of digital content (games and video); project management and communication in fashion design; artistic work in visual art and music, and language services.",
           "services_title": "What I do", "games_title": "Games in progress", "games_all": "All three games",
           "contact_title": "Contact", "contact": "Want your game in Japanese, or a small game for your museum or theatre? Write to me here.",
           "elsewhere_title": "Elsewhere", "studio": "Haus Tacorari"},
    "de": {"title": "Haus Tacorari | Salon der Glut", "meta": "Tätigkeitsbereiche",
           "desc": "Haus Tacorari aus Deutschland. Lokalisierung von Spielen ins Japanische, Browserspiele für Museen und Theater, eigene Spiele und Webdienste. Außerhalb dessen, was hier steht, arbeite ich freiberuflich im KI-Bereich; die Grundlage dafür sind meine Jahre in der KI-Sprachanalyse bei einem KI-Unternehmen. Die Arbeit für die Töpferei meiner Familie erledige ich aus der Ferne und fahre dafür ab und zu nach Japan. Und ich bin weiter intensiv künstlerisch tätig, denn die Kunst ist mein eigentliches Fach.",
           "trans": None,
           "services_title": "Was ich anbiete", "games_title": "Spiele in Arbeit", "games_all": "Alle drei Spiele",
           "contact_title": "Kontakt", "contact": "Anfragen zur Lokalisierung oder zu einem Spiel für Ihr Museum oder Theater schicken Sie bitte an diese Adresse.",
           "elsewhere_title": "Anderswo", "studio": "Haus Tacorari"},
}

# One line or two per business, for the home list. Draft (TODO 本文).
SERVICES = {
    "localization": {
        "ja": "英語やドイツ語で作られたゲームを、日本語で遊べるようにします。日本の文化的文脈も踏まえたうえでの翻訳とアドバイスをすることができます。ゲーム文化に理解があり、また日本の文化や、その他、音楽、芸術、舞台、文学等様々な文化に造形の深い訳者がこの仕事に携わります。",
        "en": "I bring games written in English or German into Japanese. Beyond the translation itself, I can advise you on how your game will land with Japanese cultural context in mind. The translator who does this work understands game culture and knows Japanese culture well, along with music, art, theatre, literature and more.",
        "de": "Ich bringe Spiele aus dem Englischen oder Deutschen ins Japanische. Neben der Übersetzung berate ich Sie auch dazu, wie Ihr Spiel vor dem japanischen kulturellen Hintergrund wirkt. Die Übersetzung übernimmt jemand, der die Spielekultur versteht und sich in der japanischen Kultur ebenso gut auskennt wie in Musik, Kunst, Theater, Literatur und mehr.",
    },
    "institutions": {
        "ja": "美術館や劇場の展示、上演のテーマ等の文脈に合わせて、ブラウザで遊べる小さなゲームを企画し、提案し、制作をします。漠然としたイメージのみがある場合でも、そのイメージをうけとり、いくつかの提案をします。",
        "en": "I plan a small browser game around the theme of an exhibition or production at a museum or theatre, propose it to you, and build it. Even if all you have is a vague picture, I'll take it and come back with a few proposals.",
        "de": "Passend zum Thema einer Ausstellung oder Inszenierung in Ihrem Museum oder Theater entwerfe ich ein kleines Browserspiel, stelle es Ihnen vor und setze es um. Auch wenn Sie nur eine vage Vorstellung haben, nehme ich sie auf und mache Ihnen mehrere Vorschläge.",
    },
    "games": {
        "ja": "いくつかのゲーム制作を進行しています。ゲーム制作を一生のしごとと考えたうえで、その制作を進めています。様々なプラットフォームで公開するように今動いています。そのうち一つは itch.io で遊べます。もう一つは Steam で公開予定です。",
        "en": "Several games of my own are in the works. I see making games as my life's work, and that is how I go about it. I'm working towards releasing them on a range of platforms. One is already playable on itch.io, and another is planned for Steam.",
        "de": "Mehrere eigene Spiele sind in Arbeit. Spiele zu machen sehe ich als meine Lebensaufgabe, und so gehe ich die Arbeit auch an. Erscheinen sollen sie auf verschiedenen Plattformen. Eines können Sie schon auf itch.io spielen, ein weiteres soll auf Steam erscheinen.",
    },
    "web": {
        "ja": "自分で作って公開しているウェブサービスです。一つは NRW の美術館マップです。ドイツのNRW州にある殆ど全ての美術館を網羅し、NRW州での美術鑑賞や研究の手助けをしたいと思っています。",
        "en": "Web tools I build and run myself. One is a map of the art museums in North Rhine-Westphalia. It covers almost every museum in the state, and I hope it helps anyone who visits or studies art in NRW.",
        "de": "Webdienste, die ich selbst baue und betreibe. Einer davon ist eine Karte der Kunstmuseen in NRW. Sie erfasst fast alle Museen des Landes, und ich hoffe, sie hilft allen, die sich in NRW Kunst ansehen oder über Kunst forschen.",
    },
}

# /localization/. Draft (TODO 本文).
LOCALIZATION = {
    "ja": {"title": "ゲームの日本語化", "line": "英語とドイツ語のゲームを、日本語に。",
           "desc": "英語とドイツ語で作られたゲームを、日本の文化的文脈を踏まえて日本語にローカライズします。料金は相談の上、お見積もりいたします。",
           "body": ["英語またはドイツ語で作られたゲーム内の文章を日本語にします。",
                    "英語やドイツ語の中には、日本語にない文化的文脈があるときがあります。またその逆もあります。AIの翻訳はいまだに文化的な文脈を踏襲した翻訳をすることが得意ではありません。その少しのずれがゲームの没入感を奪ってしまいます。"],
           "bio": "日本語、ドイツ語、英語の三つの言語で、AI の言語分析の仕事を会社に勤め本業でやっていた日本語ネイティブであり、ドイツ在住歴17年の私が行います。ゲームにおいて、日本語のマーケットは大きなマーケットであります。",
           "points": [("対応する言語", "英語から日本語、ドイツ語から日本語。"),
                      ("対応するエンジン", "Unity、Unreal、Godot。AI で作られたゲームも含め、ほかの形式でもご相談ください。"),
                      ("翻訳用テンプレート(準備中)", "ゲームの文字列を書き出して、訳して、戻すためのテンプレートを用意しています。公開までもう少しお待ちください。"),
                      ("料金", "お見積もりします。")],
           "steps_title": "作業の流れ",
           "steps": ["文字列のファイルを受け取ります", "訳します", "訳した日本語をご提案します。文化的違いにより翻訳の難しい箇所は、まとめて提案をします。", "ご意見をもとに最終稿まで直します"],
           "contact": "ご相談は、メールでどうぞ。"},
    "en": {"title": "Game localization", "line": "Your game, in Japanese.",
           "desc": "Japanese localization for games written in English or German, with Japanese cultural context in mind. Pricing is agreed with you and quoted per project.",
           "body": ["I translate the text in games made in English or German into Japanese.",
                    "English and German sometimes carry cultural context that Japanese simply doesn't have, and it works the other way round too. AI translation is still bad at carrying that context across. The gap may be small, but it is enough to pull a player out of the game."],
           "bio": "I do the work myself. Japanese is my native language, I've lived in Germany for 17 years, and before this I worked full time at a company doing AI language analysis in Japanese, German and English. In games, Japanese is a big market.",
           "points": [("Languages", "English to Japanese, and German to Japanese."),
                      ("Engines", "Unity, Unreal and Godot. AI-made games and other formats are welcome too. Just ask."),
                      ("Translation template (coming soon)", "A template for pulling your game's text out, translating it and putting it back in. It isn't ready yet."),
                      ("Rates", "Every project gets its own quote.")],
           "steps_title": "How it works",
           "steps": ["You send me the string files", "I translate them", "You get the Japanese text as a proposal. Passages that are hard to translate because of cultural differences come to you together, with my suggestions", "I revise it based on your feedback, through to the final version"],
           "contact": "Tell me about your game."},
    "de": {"title": "Spiele-Lokalisierung", "line": "Ihr Spiel auf Japanisch.",
           "desc": "Lokalisierung von Spielen aus dem Englischen und Deutschen ins Japanische, mit Blick auf den kulturellen Kontext. Den Preis vereinbaren wir nach Absprache per Kostenvoranschlag.",
           "body": ["Ich übersetze die Texte in Spielen, die auf Englisch oder Deutsch entstanden sind, ins Japanische.",
                    "Im Englischen und Deutschen steckt manchmal kultureller Kontext, den es im Japanischen so nicht gibt, und umgekehrt ist es genauso. KI-Übersetzungen tun sich damit bis heute schwer. Schon eine kleine Verschiebung kann reichen, um die Spielenden aus dem Spiel zu reißen."],
           "bio": "Die Übersetzung übernehme ich selbst. Japanisch ist meine Muttersprache, ich lebe seit 17 Jahren in Deutschland und war hauptberuflich in einem Unternehmen in der KI-Sprachanalyse für Japanisch, Deutsch und Englisch tätig. Für Spiele ist Japan ein großer Markt.",
           "points": [("Sprachen", "Englisch nach Japanisch und Deutsch nach Japanisch."),
                      ("Engines", "Unity, Unreal und Godot. Auch mit KI erstellte Spiele und andere Formate sehe ich mir gern an. Fragen Sie einfach."),
                      ("Übersetzungsvorlage (in Vorbereitung)", "Eine Vorlage, mit der Sie die Texte Ihres Spiels exportieren, übersetzen lassen und wieder einspielen. Sie ist noch nicht fertig."),
                      ("Kosten", "Sie bekommen für jedes Projekt einen eigenen Kostenvoranschlag.")],
           "steps_title": "So läuft es ab",
           "steps": ["Sie schicken mir die Textdateien", "Ich übersetze", "Sie erhalten den japanischen Text als Vorschlag. Stellen, die wegen kultureller Unterschiede schwer zu übertragen sind, bekommen Sie gesammelt mit meinen Vorschlägen", "Ich überarbeite ihn nach Ihren Rückmeldungen bis zur Endfassung"],
           "contact": "Erzählen Sie mir von Ihrem Spiel."},
}

# /institutions/. Draft (TODO 本文).
INSTITUTIONS = {
    "ja": {"title": "文化施設のためのゲーム", "line": "展示に合わせて、小さなゲームを。",
           "desc": "美術館、博物館、劇場の展示や上演に合わせて、ブラウザで遊べる小さなゲームを作ります。なにかの生態を伝えるためのゲームから、美術作品のテーマになぞらえたゲームまでさまざまな形態のゲームをご提案します。",
           "body": ["美術館、博物館、劇場の展示や上演に合わせて、ブラウザで遊べる小さなゲームを作ります。ウェブサイトに乗せるようのものでも、来場者が自分のスマートフォンで開くだけで遊べるものでも。"],
           "sample": "見本として、NRW の美術館を地図で探せる「NRW美術館マップ」を作っています。そのマップを利用して、遊べる仕掛けも考えています。",
           "sample_link": "NRW美術館マップについて",
           "contact": "展示や上演の計画があり、ゲーム制作のアイデアがあるのなら、メールでお知らせください。"},
    "en": {"title": "Games for institutions", "line": "A small game for your exhibition.",
           "desc": "Small browser games for art museums, other museums and theatres, made to go with an exhibition or a production. I can propose many kinds, from a game that shows how some living thing lives to one built around the theme of an artwork.",
           "body": ["For art museums, other museums and theatres, I make small browser games that belong to one exhibition or one production. They can sit on your website, or visitors can simply open them on their own phones and play."],
           "sample": "As a working example, I'm building the NRW Museum Map, a way to find art spaces across North Rhine-Westphalia. I'm also thinking about ways to play built on that map.",
           "sample_link": "About the NRW Museum Map",
           "contact": "If you have an exhibition or production coming up and an idea for a game, write to me."},
    "de": {"title": "Spiele für Institutionen", "line": "Ein kleines Spiel zu Ihrer Ausstellung.",
           "desc": "Kleine Browserspiele für Kunst- und andere Museen sowie Theater, passend zu einer Ausstellung oder Inszenierung. Ich schlage ganz unterschiedliche Formen vor, vom Spiel, das zeigt, wie ein Lebewesen lebt, bis zum Spiel, das das Thema eines Kunstwerks aufgreift.",
           "body": ["Für Kunst- und andere Museen sowie Theater entwickle ich kleine Browserspiele, die zu einer bestimmten Ausstellung oder Inszenierung gehören. Sie können auf Ihrer Website laufen, oder Ihr Publikum öffnet sie einfach auf dem eigenen Smartphone und spielt."],
           "sample": "Als Beispiel entsteht gerade die NRW-Museumskarte, mit der sich Kunstorte in ganz NRW finden lassen. Auf Grundlage dieser Karte denke ich auch über Elemente zum Spielen nach.",
           "sample_link": "Mehr zur NRW-Museumskarte",
           "contact": "Planen Sie eine Ausstellung oder eine Inszenierung und haben eine Idee für ein Spiel? Schreiben Sie mir."},
}

# /web/. One card per service; more will follow. Draft (TODO 本文). No launch date (spec).
WEB = {
    "ja": {"title": "ウェブサービス", "line": "自分で作って、公開する。",
           "desc": "Haus Tacorari が自分で作って公開するウェブサービス。最初の一つは NRW美術館マップ(制作中)。",
           "body": ["Haus Tacorari が自分で作り、公開しているウェブサービスです。"],
           "cards": [("NRW美術館マップ", "制作中",
                      ["NRW の美術館、と主要なKunstvereinを、地図と一覧で探せるサービスです。現代美術、歴史、モダン、工芸といった種類で絞り込めます。",
                       "デュッセルドルフでは、同じ地図の上で謎解きゲームができるようになる予定です。"])]},
    "en": {"title": "Web services", "line": "Things I build and put online.",
           "desc": "Web tools that Haus Tacorari builds and runs. The first is the NRW Museum Map, in progress.",
           "body": ["Web tools I build and run myself."],
           "cards": [("NRW Museum Map", "In progress",
                      ["Find the museums of North Rhine-Westphalia and its major Kunstvereine, on a map or in a list. You can narrow it down by type, such as contemporary art, history, modern art or crafts.",
                       "In Düsseldorf, the same map will also hold a puzzle game."])]},
    "de": {"title": "Webdienste", "line": "Selbst gebaut und online gestellt.",
           "desc": "Webdienste von Haus Tacorari. Der erste ist die NRW-Museumskarte, die gerade entsteht.",
           "body": ["Webdienste, die ich selbst baue und betreibe."],
           "cards": [("NRW-Museumskarte", "In Arbeit",
                      ["Die Museen in NRW und die wichtigsten Kunstvereine, auf der Karte oder als Liste. Sie können nach Sparten filtern, etwa Gegenwartskunst, Geschichte, Moderne oder Kunsthandwerk.",
                       "In Düsseldorf wird es auf derselben Karte außerdem ein Rätselspiel geben."])]},
}

ABOUT_UPDATED = "2026-12-02"
# The maker's page (about/). The first two Japanese paragraphs are the user's own words: do not edit them. Draft copy written 2026-12-02 from the user's own description; see CONTENT.md.
ABOUT = {
    "ja": {
        "title": "作り手", "line": "ドイツに住んで、ひとりでゲームを作っている。",
        "desc": "ドイツに住みながら、Godot でひとりでゲームを作っています。日本の民話や食、器を題材にしています。",
        "body": ["ドイツに住む日本人で、個人でゲームを開発しています。エンジンはGodotです。",
                 "実家は焼き物の窯元です。美大を日本とドイツで卒業し、美術と音楽、民謡にも親しんできました。通訳としてのフリーランスの経験の後、小さなファッションブランドで生産管理の仕事をしたり、ITの企業でAIの言語分析の仕事をしていました。",
                 "題材にするのは、日本の民話や食文化、器といった、自分の根っこにあるものが多いです。"],
        "roots_title": "根っこにあるもの",
        "roots": [("民話", "tsukumogami", "tsukumogami_01_board.jpg", "古い道具は、百年たつと妖怪になる",
                   "長く使われた道具には魂が宿り、付喪神になる。そんな言い伝えを、駒を置くと音楽が鳴る盤にしました。"),
                  ("食", "stella", "stella_02_burning-village.jpg", "食べたものが、体になる",
                   "狼の母ステラは、狩った獣を食べ、その獣の姿を継いだ子を産みます。食べることが、そのまま群れの形を決めていきます。"),
                  ("器", "oribe", "oribe_03_stack.jpg", "歪みも美としてとらえる",
                   "織部焼は、ゆがんだ形をよしとする器です。窯場に残った器を積んで崩すと、その崩れ方から猫が生まれます。")],
        "work_title": "作り方",
        "work": [("ひとりで作る", "企画から Godot での組み立てまで、ひとりで手を動かしています。『ステラは狼である。』の物語は自分で書いたものです。"),
                 ("作り方を隠さない", "生成 AI に何を頼み、何を自分の手でやっているかを、YouTube の制作記録で公開しています。")],
        "contact": "お仕事のご相談や取材、感想は、メールでどうぞ。",
        "name": "Haus Tacorari", "name_sub": None, "note": None,
    },
    "en": {
        "title": "About", "line": "I live in Germany and make games on my own.",
        "desc": "A Japanese game developer in Germany, making games alone in Godot from Japanese folk tales, food and pottery.",
        "body": ["I'm a Japanese game developer based in Germany, working on my own. The engine is Godot.",
                 "My family runs a pottery kiln. I graduated from art school in both Japan and Germany, and art and music have long been part of my life, and so has min'yō, Japanese folk song. After freelancing as an interpreter, I worked in production management for a small fashion label, then in AI language analysis at an IT company.",
                 "Most of my subjects come from my own roots, in Japanese folk tales, food culture and pottery."],
        "roots_title": "Where the games come from",
        "roots": [("Folk tales", "tsukumogami", "tsukumogami_01_board.jpg", "Leave a tool a hundred years, and it becomes a spirit",
                   "Old stories say that things used for long enough grow souls and become tsukumogami. Here they are pieces on a board, and they play music."),
                  ("Food", "stella", "stella_02_burning-village.jpg", "What you eat becomes you",
                   "Stella, a wolf mother, eats what she hunts and bears children shaped by it. What she eats decides what her pack becomes."),
                  ("Pottery", "oribe", "oribe_03_stack.jpg", "Seeing beauty in the warped",
                   "Oribe ware treats warped shapes as beautiful. Stack the bowls left in the kiln yard until they fall, and a cat is born from the way they break.")],
        "work_title": "How I work",
        "work": [("On my own", "From the first idea to putting it together in Godot, I do the work myself. I wrote the story of Stella Is a Wolf myself, too."),
                 ("In the open", "The YouTube devlog shows what I ask generative AI to do, and what I still do by hand.")],
        "contact": "For work, press, or just to say what you thought, write to me.",
        "name": "Haus Tacorari", "name_sub": None, "note": None,
    },
    # German: draft from the English page (TODO 本文)
    "de": {
        "title": "Über mich", "line": "Ich lebe in Deutschland und entwickle Spiele allein.",
        "desc": "Haus Tacorari kommt aus Japan, lebt in Deutschland und entwickelt allein Spiele in Godot, ausgehend von japanischen Volkserzählungen, Essen und Keramik.",
        "body": ["Ich komme aus Japan, lebe in Deutschland und entwickle Spiele auf eigene Faust. Meine Engine ist Godot.",
                 "Meine Familie betreibt eine Töpferei mit eigenem Brennofen. Ich habe an Kunsthochschulen in Japan und in Deutschland meinen Abschluss gemacht. Kunst und Musik begleiten mich schon lange, ebenso Min'yō, das japanische Volkslied. Nachdem ich freiberuflich als Sprachmittler gearbeitet hatte, war ich bei einem kleinen Modelabel im Produktionsmanagement tätig und danach in einem IT-Unternehmen in der KI-Sprachanalyse.",
                 "Meine Themen kommen meist aus meinen eigenen Wurzeln, aus japanischen Volkserzählungen, der Esskultur und der Keramik."],
        "roots_title": "Woher die Spiele kommen",
        "roots": [("Volkserzählungen", "tsukumogami", "tsukumogami_01_board.jpg", "Nach hundert Jahren bekommt ein Werkzeug eine Seele",
                   "Alte Geschichten erzählen, dass Dinge, die lange genug benutzt werden, eine Seele bekommen und zu Tsukumogami werden. Hier sind sie Spielsteine auf einem Brett, und sie machen Musik."),
                  ("Essen", "stella", "stella_02_burning-village.jpg", "Man wird, was man isst",
                   "Die Wolfsmutter Stella frisst, was sie jagt, und bringt Junge zur Welt, die davon geprägt sind. Was sie frisst, bestimmt, was aus ihrem Rudel wird."),
                  ("Keramik", "oribe", "oribe_03_stack.jpg", "Auch das Schiefe ist schön",
                   "Oribe-Keramik hält verzogene Formen für schön. Wer die Schalen aus dem Hof der Töpferei stapelt, bis sie fallen, bekommt aus den Scherben eine Katze.")],
        "work_title": "Wie ich arbeite",
        "work": [("Allein", "Von der ersten Idee bis zum Zusammenbau in Godot mache ich alles selbst. Auch die Geschichte von Stella Is a Wolf habe ich selbst geschrieben."),
                 ("Offen", "Im YouTube-Devlog zeige ich, was ich generativer KI überlasse und was ich weiterhin von Hand mache.")],
        "contact": "Für Aufträge, Presseanfragen oder einfach Ihre Meinung schreiben Sie mir gern.",
        "name": "Haus Tacorari", "name_sub": None, "note": None,
    },
}

ADDRESS_HTML = "Soya Arakawa<br>Salon der Glut<br>c/o Block Services<br>Stuttgarter Str. 106<br>70736 Fellbach<br>Deutschland"
MAIL_LINK = '<a href="mailto:haustacorari@gmail.com">haustacorari@gmail.com</a>'
GITHUB_PRIVACY = "https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement"

PRIVACY = {
    "ja": f"""<p class="updated">最終更新: 2026年11月14日</p>
<p>このページでは、Salon der Glut の運営者(以下「私」)が、このサイトと、自分の YouTube チャンネルの運営に使う道具で、個人に関する情報をどう扱うかを説明します。EU 一般データ保護規則(GDPR)に基づく説明です。</p>
<h2>責任者</h2>
<p>{ADDRESS_HTML}<br>メール: {MAIL_LINK}</p>
<h2>このサイトの配信(GitHub Pages)</h2>
<p>このサイトは、GitHub, Inc.(88 Colton Street, San Francisco, CA 94107, USA)の GitHub Pages で配信しています。ページを開くと、GitHub は配信と安全のために、IP アドレス、日時、開いたページ、ブラウザの種類などのアクセス記録を処理します。この処理は、サイトを安定して安全に届けるという私の正当な利益に基づきます(GDPR 第6条第1項 f)。情報は米国で処理されることがあります。詳しくは <a href="{GITHUB_PRIVACY}">GitHub のプライバシーに関する声明</a>をご覧ください。</p>
<p>私自身は、アクセス解析、Cookie、外部のフォントや追跡の仕組みを使っていません。ページは外部のサーバーから何も読み込みません。</p>
<h2>メールでのお問い合わせ</h2>
<p>メールをいただいた場合、返信のためだけに、お名前、メールアドレス、本文を使います(GDPR 第6条第1項 b または f)。用件が済み、保存の義務がなくなれば削除します。</p>
<h2>YouTube の投稿道具</h2>
<p>私は、YouTube API サービスを使って、制作記録の動画を自分のチャンネル(Haus Tacorari)に上げ、公開日時を予約する道具を使っています。</p>
<ul>
<li>使う人は、私自身だけです。ほかの人のアカウントにはつながりません。</li>
<li>読み書きするのは、Haus Tacorari のチャンネルの情報(動画のアップロード、タイトル、説明、公開日時、サムネイル)と、チャンネル名の確認だけです。</li>
<li>ログインの情報(アクセストークン)は、私の作業用のコンピューターの中だけに保存し、外部に送ったり共有したりしません。</li>
<li>取得した情報を、広告、販売、第三者への提供に使いません。</li>
<li>アクセスの許可は、<a href="https://myaccount.google.com/permissions">Google アカウントのセキュリティ設定</a>からいつでも取り消せます。</li>
</ul>
<p>この道具には、<a href="https://www.youtube.com/t/terms">YouTube の利用規約</a>と <a href="https://policies.google.com/privacy">Google のプライバシーポリシー</a>も適用されます。</p>
<h2>あなたの権利</h2>
<p>あなたには、自分に関する情報について、開示(第15条)、訂正(第16条)、削除(第17条)、処理の制限(第18条)、データポータビリティ(第20条)、異議(第21条)を求める権利があります。ご連絡は上のメールアドレスへどうぞ。監督機関に苦情を申し立てることもできます。私の所在地の監督機関は、バーデン=ヴュルテンベルク州のデータ保護・情報自由委員(LfDI Baden-Württemberg)です。</p>""",
    "en": f"""<p class="updated">Last updated: 14 November 2026</p>
<p>This page explains how I, the person behind Salon der Glut, handle personal data on this website and in the tool I use to run my own YouTube channel, as required by the EU General Data Protection Regulation (GDPR).</p>
<h2>Controller</h2>
<p>{ADDRESS_HTML}<br>Email: {MAIL_LINK}</p>
<h2>Hosting (GitHub Pages)</h2>
<p>The site is served by GitHub Pages, run by GitHub, Inc., 88 Colton Street, San Francisco, CA 94107, USA. When you open a page, GitHub processes access data such as your IP address, the time, the page requested and your browser type, to deliver the site and keep it secure. The legal basis is my legitimate interest in a stable, secure website (Art. 6(1)(f) GDPR). This data may be processed in the United States. See the <a href="{GITHUB_PRIVACY}">GitHub General Privacy Statement</a>.</p>
<p>I use no analytics, no cookies, and no external fonts or trackers. The pages load nothing from third-party servers.</p>
<h2>Email</h2>
<p>If you write to me, I use your name, email address and message only to reply (Art. 6(1)(b) or (f) GDPR). I delete them once the matter is settled and no retention duty applies.</p>
<h2>My YouTube publishing tool</h2>
<p>I use the YouTube API Services in a small tool that uploads my devlog videos to my own channel, Haus Tacorari, and schedules when they go public.</p>
<ul>
<li>I am its only user. It does not connect to anyone else's account.</li>
<li>It reads and writes data for the Haus Tacorari channel only: video uploads, titles, descriptions, publish times and thumbnails, plus a check of the channel name.</li>
<li>The sign-in token stays on my own work computer. I do not send it anywhere or share it.</li>
<li>I do not use any of this data for advertising, sell it, or pass it to third parties.</li>
<li>Access can be revoked at any time in your <a href="https://myaccount.google.com/permissions">Google Account security settings</a>.</li>
</ul>
<p>The <a href="https://www.youtube.com/t/terms">YouTube Terms of Service</a> and the <a href="https://policies.google.com/privacy">Google Privacy Policy</a> also apply to this tool.</p>
<h2>Your rights</h2>
<p>You have the right of access (Art. 15), rectification (Art. 16), erasure (Art. 17), restriction of processing (Art. 18), data portability (Art. 20) and objection (Art. 21). Write to the address above. You may also lodge a complaint with a supervisory authority. Mine is the State Commissioner for Data Protection and Freedom of Information of Baden-Württemberg (LfDI Baden-Württemberg).</p>""",
    # German: translated from the English version (TODO 本文: check before relying on it)
    "de": f"""<!-- TODO 本文 -->
<p class="updated">Zuletzt aktualisiert: 14. November 2026</p>
<p>Hier erkläre ich, wie ich personenbezogene Daten auf dieser Website von Salon der Glut verarbeite und in dem Werkzeug, mit dem ich meinen eigenen YouTube-Kanal betreibe. Grundlage ist die Datenschutz-Grundverordnung der EU (DSGVO).</p>
<h2>Verantwortlicher</h2>
<p>{ADDRESS_HTML}<br>E-Mail: {MAIL_LINK}</p>
<h2>Hosting (GitHub Pages)</h2>
<p>Diese Website wird über GitHub Pages ausgeliefert, einen Dienst der GitHub, Inc., 88 Colton Street, San Francisco, CA 94107, USA. Wenn Sie eine Seite aufrufen, verarbeitet GitHub Zugriffsdaten wie Ihre IP-Adresse, die Uhrzeit, die aufgerufene Seite und den Browsertyp, um die Website auszuliefern und abzusichern. Rechtsgrundlage ist mein berechtigtes Interesse an einer stabilen und sicheren Website (Art. 6 Abs. 1 lit. f DSGVO). Die Daten können in den USA verarbeitet werden. Näheres steht in der <a href="{GITHUB_PRIVACY}">Datenschutzerklärung von GitHub</a>.</p>
<p>Ich setze keine Analysedienste, keine Cookies und keine externen Schriftarten oder Tracker ein. Die Seiten laden nichts von fremden Servern.</p>
<h2>E-Mail</h2>
<p>Wenn Sie mir schreiben, verwende ich Ihren Namen, Ihre E-Mail-Adresse und Ihre Nachricht nur, um zu antworten (Art. 6 Abs. 1 lit. b oder f DSGVO). Sobald die Sache erledigt ist und keine Aufbewahrungspflicht mehr besteht, lösche ich die Daten.</p>
<h2>Mein Werkzeug für YouTube</h2>
<p>Ich nutze die YouTube API Services in einem kleinen Werkzeug, das meine Devlog-Videos auf meinen eigenen Kanal Haus Tacorari hochlädt und den Zeitpunkt der Veröffentlichung plant.</p>
<ul>
<li>Nur ich nutze es. Es verbindet sich mit keinem fremden Konto.</li>
<li>Es liest und schreibt ausschließlich Daten des Kanals Haus Tacorari, also Video-Uploads, Titel, Beschreibungen, Veröffentlichungszeiten und Vorschaubilder, und prüft den Kanalnamen.</li>
<li>Das Anmelde-Token bleibt auf meinem eigenen Arbeitsrechner. Ich schicke es nirgendwohin und gebe es nicht weiter.</li>
<li>Ich verwende diese Daten nicht für Werbung, verkaufe sie nicht und gebe sie nicht an Dritte weiter.</li>
<li>Den Zugriff können Sie jederzeit in den <a href="https://myaccount.google.com/permissions">Sicherheitseinstellungen Ihres Google-Kontos</a> widerrufen.</li>
</ul>
<p>Für dieses Werkzeug gelten außerdem die <a href="https://www.youtube.com/t/terms">Nutzungsbedingungen von YouTube</a> und die <a href="https://policies.google.com/privacy">Datenschutzerklärung von Google</a>.</p>
<h2>Ihre Rechte</h2>
<p>Sie haben das Recht auf Auskunft (Art. 15), Berichtigung (Art. 16), Löschung (Art. 17), Einschränkung der Verarbeitung (Art. 18), Datenübertragbarkeit (Art. 20) und Widerspruch (Art. 21 DSGVO). Schreiben Sie mir dazu an die oben genannte Adresse. Sie können sich außerdem bei einer Aufsichtsbehörde beschweren. Für mich zuständig ist der Landesbeauftragte für den Datenschutz und die Informationsfreiheit Baden-Württemberg (LfDI Baden-Württemberg).</p>""",
}

IMPRESSUM_DE = f"""<h2 lang="de">Impressum</h2>
<div lang="de">
<p><strong>Angaben gemäß § 5 DDG</strong><br>{ADDRESS_HTML}</p>
<p><strong>Kontakt</strong><br>E-Mail: {MAIL_LINK}</p>
<p><strong>Umsatzsteuer</strong><br>Gemäß § 19 UStG wird keine Umsatzsteuer berechnet (Kleinunternehmerregelung).</p>
<p><strong>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</strong><br>Soya Arakawa, Anschrift wie oben.</p>
<p><strong>Verbraucherstreitbeilegung</strong><br>Ich bin nicht bereit und nicht verpflichtet, an Streitbeilegungsverfahren vor einer Verbraucherschlichtungsstelle teilzunehmen.</p>
</div>"""

IMPRESSUM = {
    "ja": IMPRESSUM_DE + f"""
<h2>運営者情報(日本語訳)</h2>
<p>ドイツの法律(デジタルサービス法 § 5)に基づく表示です。正文は上のドイツ語です。</p>
<p><strong>運営者</strong><br>{ADDRESS_HTML}</p>
<p><strong>連絡先</strong><br>メール: {MAIL_LINK}</p>
<p><strong>売上税</strong><br>ドイツ売上税法 § 19(小規模事業者の特例)により、売上税は課していません。</p>
<p><strong>内容の責任者(州間メディア協定 § 18 第2項)</strong><br>Soya Arakawa(所在地は上と同じ)</p>
<p><strong>消費者紛争の調停</strong><br>消費者調停機関での紛争解決の手続きには参加しません。参加の義務もありません。</p>""",
    "en": IMPRESSUM_DE + f"""
<h2>Legal notice (English translation)</h2>
<p>German law requires this notice (§ 5 of the Digital Services Act, DDG). The German text above is authoritative.</p>
<p><strong>Provider</strong><br>{ADDRESS_HTML}</p>
<p><strong>Contact</strong><br>Email: {MAIL_LINK}</p>
<p><strong>VAT</strong><br>No VAT is charged under § 19 UStG (small business scheme).</p>
<p><strong>Responsible for content under § 18(2) MStV</strong><br>Soya Arakawa, address as above.</p>
<p><strong>Consumer dispute resolution</strong><br>I am neither willing nor obliged to take part in dispute resolution proceedings before a consumer arbitration board.</p>""",
    "de": IMPRESSUM_DE,
}


YT_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8">'
           '<rect x="2.5" y="5" width="19" height="14" rx="4"/><path d="M10 9.2v5.6l4.8-2.8z" fill="currentColor" stroke="none"/></svg>')

PLAY_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M7 4.5v15l12.5-7.5z"/></svg>')
MAIL_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">'
             '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="m3.8 7 8.2 6.2L20.2 7"/></svg>')
SHIRT_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">'
              '<path d="M8.5 3.5 3 6.5l2 4 2-1V20.5h10V9.5l2 1 2-4-5.5-3c-.5 1.6-1.9 2.5-3.5 2.5s-3-.9-3.5-2.5z"/></svg>')


def play_button(t):
    # 遊べるゲームは、itch.io のプロフィールではなくそのゲームのページへ(1クリック減らす)
    return f'<p class="play"><a class="button button--solid" href="{t.get("play_url", ITCH)}">{PLAY_ICON}{e(t["play"])}</a></p>'


def shop(u):
    return (f'<section class="channel shop"><p>{e(u["shop_text"])}</p>'
            f'<a class="button" href="{REDBUBBLE}">{SHIRT_ICON}{e(u["shop_button"])}</a></section>')


CUP_ICON = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round">'
            '<path d="M4 8.5h13v5.5a5 5 0 0 1-5 5H9a5 5 0 0 1-5-5z"/><path d="M17 10h1.5a2.5 2.5 0 0 1 0 5H17"/>'
            '<path d="M10.5 15.5s-2.5-1.5-2.5-3a1.3 1.3 0 0 1 2.5-.5 1.3 1.3 0 0 1 2.5.5c0 1.5-2.5 3-2.5 3z" fill="currentColor" stroke="none"/></svg>')


def support(u):
    # 拠点はこのサイト(2026-12-02)。支援の入り口を、シャツと同じ形で置く
    return (f'<section class="channel shop support"><p>{e(u["support_text"])}</p>'
            f'<a class="button" href="{KOFI}">{CUP_ICON}{e(u["support_button"])}</a></section>')


CONTRACT = """<!--
THESIS: every page opens as the devlog's prompt card. One typed line, then the game answers in pictures. Refuses the studio default of a hero image over a grid of game cards.
OWN-WORLD: near-black #080606 ground, warm ink #eee6dc, dim #a1968d, one ember gold #d9ad5e (from the flame logo) for action, steel #b0bec8 for the AI reply. A 3px rounded prompt frame with a block cursor; mincho titles, gothic captions, Palatino for Latin. The video's picture window with one caption line beneath.
STORY: a player who came from a Short recognises the card and sees three games as three prompts. They open one, read what it is, and go to the channel.
FIRST VIEWPORT: the flame mark and "Salon der Glut" top left, JA/EN top right. The prompt card fills the column and types "ゲームを三つ、作っている。"; the AI reply follows. The first game's picture window starts below the fold line on desktop and in view on phones.
FORM: devlog prompt card, my 1st of 7. Seed key 8dda7d13 (user chose the pick over the roll).
FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance
-->"""


def web_images():
    src = os.path.join(ROOT, "images")
    out = os.path.join(src, "web")
    os.makedirs(out, exist_ok=True)
    sizes = {}
    for name in os.listdir(src):
        if not name.endswith(".jpg"):
            continue
        im = Image.open(os.path.join(src, name)).convert("RGB")
        pixel = name.startswith("oribe_") and name != "oribe_03_stack.jpg"
        if im.width > 1280:
            im = im.resize((1280, round(im.height * 1280 / im.width)), Image.NEAREST if pixel else Image.LANCZOS)
        im.save(os.path.join(out, name), quality=84, optimize=True, progressive=True)
        sizes[name] = im.size
    return sizes


def rel(depth):
    return "../" * depth


def asset(depth, name):
    # a version from the file's content, so browsers fetch a changed CSS or JS file instead of a cached one
    with open(os.path.join(ROOT, "assets", name), "rb") as f:
        v = hashlib.sha1(f.read()).hexdigest()[:8]
    return f"{rel(depth)}assets/{name}?v={v}"


def href(lang, page, depth):
    # a page that has no version in this language links to its English version
    if lang not in avail(page):
        lang = "en"
    base = rel(depth) + PREFIX[lang]
    return base + PATH[page] if PATH[page] else (base or "./")


def absolute(lang, page):
    return SITE + PREFIX[lang] + PATH[page]


def depth_of(lang, page):
    return (1 if PREFIX[lang] else 0) + PATH[page].count("/")


def img(sizes, depth, name, alt, lazy=True, cls=""):
    w, h = sizes[name]
    return (f'<img src="{rel(depth)}images/web/{name}" width="{w}" height="{h}" alt="{e(alt)}"'
            f'{" loading=\"lazy\"" if lazy else ""} decoding="async"{f" class=\"{cls}\"" if cls else ""}>')


def prompt(lang, line, reply=None, date=UPDATED):
    u = UI[lang]
    r = (f'<p class="prompt__reply"><b>{u["ai"]}</b>{e(reply)}</p>' if reply else "")
    return (f'<section class="prompt" aria-label="{e(u["prompt"])}">'
            f'<div class="prompt__meta"><span>{u["prompt"]}</span><span>{date}</span></div>'
            f'<div class="prompt__box"><span class="prompt__caret" aria-hidden="true">&gt;</span>'
            f'<h1 class="prompt__line" data-type>{e(line)}</h1>{r}</div></section>')


def shell(lang, page, depth, title, desc, body):
    links = "\n".join(f'<a href="{url}">{name}</a>' for name, url in LINKS)
    u = UI[lang]

    def current(p):
        if p == page:
            return ' aria-current="page"'
        return ' aria-current="true"' if PARENT.get(page) == p else ""

    nav = "".join(f'<a href="{href(lang, p, depth)}"{current(p)}>{e(u["nav"][p])}</a>' for p in NAV)
    # the switch goes to the same page in the other language, or to that language's home if there is none
    langs = "".join(f'<span lang="{L}">{L.upper()}</span>' if L == lang else
                    f'<a href="{href(L, page if L in avail(page) else "home", depth)}" lang="{L}" hreflang="{L}">{L.upper()}</a>'
                    for L in LANGS)
    alternates = "\n".join(f'<link rel="alternate" hreflang="{L}" href="{absolute(L, page)}">' for L in avail(page))
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{absolute("ja", page)}">'
    full_title = title if page == "home" else f"{title} | Salon der Glut"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">{(chr(10) + EMBER_HEAD) if page == "home" else ""}
<title>{e(full_title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#080606">
<link rel="icon" href="{rel(depth)}assets/favicon.png">
<link rel="canonical" href="{absolute(lang, page)}">
{alternates}
<meta property="og:title" content="{e(full_title)}">
<meta property="og:description" content="{e(desc)}">
<link rel="stylesheet" href="{asset(depth, "site.css")}">
</head>
<body>
{CONTRACT}
<a class="skip" href="#main">{u["skip"]}</a>
<header class="bar">
<a class="bar__home" href="{href(lang, "home", depth)}"><img src="{rel(depth)}assets/mark-192.png" width="40" height="40" alt=""><span class="bar__name">Salon der Glut</span></a>
<nav aria-label="Site">{nav}<span class="lang">{langs}</span></nav>
</header>
<main id="main">
{body}
</main>
<p class="verdict" aria-hidden="true">{u["verdict"][0]}<br>{u["verdict"][1]}</p>
<footer>
<span>&copy; 2026 Salon der Glut</span>
<a href="mailto:{MAIL}">{MAIL}</a>
<a href="{YOUTUBE}">YouTube</a>
{links}
<a class="spacer" href="{href(lang, "privacy", depth)}">{u["privacy"]}</a>
<a href="{href(lang, "impressum", depth)}" lang="de">Impressum</a>
</footer>
<script src="{asset(depth, "type.js")}" defer></script>{f'{chr(10)}<script src="{asset(depth, "ember.js")}" defer></script>' if page == "home" else ""}
</body>
</html>
"""


def games_page(lang, sizes, depth):
    # the old home page, moved to /games/ as it was
    u = UI[lang]
    h = HOME[lang]
    parts = [prompt(lang, h["line"], h["reply"])]
    if lang == "de":
        parts.insert(0, TODO)
    if h.get("note"):
        parts.append(f'<p class="note">{e(h["note"])}</p>')
    for i, g in enumerate(("stella", "oribe", "tsukumogami")):
        G = GAMES[g]
        t = G[lang]
        first = G["grid"][0]
        parts.append(
            f'<article class="episode{" pixel" if G["pixel"] else ""}"><a href="{href(lang, g, depth)}">'
            f'<figure class="shot">{img(sizes, depth, first, t["grid_captions"][0], lazy=i > 0)}'
            f'<figcaption>{e(t["home_caption"])}</figcaption></figure>'
            f'<h2 class="episode__title">{e(t["title"])}</h2>'
            f'<p class="episode__where">{e(t["where"])} · {e(t.get("status", u["dev"]))}</p>'
            f'<span class="episode__go">{u["go"]} &rarr;</span></a></article>')
        if "play" in t:
            parts.append(play_button(t))
    parts.append(shop(u))
    parts.append(support(u))
    parts.append(f'<section class="channel"><p>{e(u["channel_text"])}</p>'
                 f'<a class="button" href="{YOUTUBE}">{YT_ICON}{e(u["channel_button"])}</a></section>')
    parts.append(f'<section class="titlecard" aria-label="Salon der Glut"><img class="titlecard__mark" src="{rel(depth)}assets/mark-512.png" width="512" height="512" alt=""><p class="titlecard__name" lang="de">Salon der Glut</p>'
                 f'<p class="titlecard__studio">{e(h["studio"])}</p></section>')
    return "\n".join(parts)


def mail_block(text, title=None):
    head = f'<h2 class="section-title">{e(title)}</h2>' if title else ""
    return (f'{head}<section class="channel contact"><p>{e(text)}</p>'
            f'<a class="button" href="mailto:{MAIL}">{MAIL_ICON}{MAIL}</a></section>')


def mini_games(lang, sizes, depth):
    # the three games as small cards; the itch.io button stays under Cats and Oribe
    u = UI[lang]
    cards = []
    for g in ("stella", "oribe", "tsukumogami"):
        G = GAMES[g]
        t = G[lang]
        play = (f'<a class="button button--solid button--small" href="{t["play_url"]}">{PLAY_ICON}{e(t["play"])}</a>'
                if "play" in t else "")
        cards.append(
            f'<li class="mini{" pixel" if G["pixel"] else ""}"><a class="mini__link" href="{href(lang, g, depth)}">'
            f'{img(sizes, depth, G["grid"][0], t["grid_captions"][0])}'
            f'<h3 class="mini__title">{e(t["title"])}</h3>'
            f'<p class="mini__where">{e(t["where"])} · {e(t.get("status", u["dev"]))}</p>'
            f'<p class="mini__caption">{e(t["home_caption"])}</p></a>{play}</li>')
    return '<ul class="minis">' + "".join(cards) + "</ul>"


def elsewhere(lang, title):
    # Redbubble, Ko-fi, YouTube and the schedule, together and small, near the bottom of home
    u = UI[lang]
    rows = [(u["channel_text"], YOUTUBE, YT_ICON, u["channel_button"]),
            (u["support_text"], KOFI, CUP_ICON, u["support_button"]),
            (u["shop_text"], REDBUBBLE, SHIRT_ICON, u["shop_button"])]
    return (f'<section class="elsewhere"><h2 class="elsewhere__title">{e(title)}</h2><ul>'
            + "".join(f'<li><p>{e(text)}</p><a href="{url}">{icon}{e(label)}</a></li>' for text, url, icon, label in rows)
            + "</ul></section>")


# ---------- home: the four squares (spec, stage 3, plan E) ----------
# Each business gets one ember square with a small drawing inside. Strokes carry pathLength="1" so
# assets/ember.js can draw them in. Positions are hand-placed (not a grid): x %, y % of the field,
# first pair for wide screens, second for phones.
EMBER_POS = {"localization": (15, 26, 24, 15), "web": (68, 20, 77, 33),
             "institutions": (40, 62, 25, 60), "games": (85, 58, 76, 79)}


def _nrw():
    # North Rhine-Westphalia, a rough outline from real border points (lon, lat), and real museum
    # locations. Projected into an 80 x 80 box inside the 100 x 100 square.
    border = [(6.99, 52.24), (7.55, 52.42), (8.30, 52.45), (8.70, 52.53), (9.00, 52.40), (9.17, 52.12),
              (9.46, 51.65), (9.15, 51.45), (8.70, 51.22), (8.47, 51.00), (8.25, 50.86), (8.05, 50.70),
              (7.65, 50.78), (7.25, 50.60), (6.90, 50.38), (6.40, 50.32), (6.25, 50.55), (6.02, 50.75),
              (5.87, 51.05), (6.17, 51.35), (6.05, 51.62), (5.95, 51.80), (6.40, 51.86), (6.83, 51.97)]
    museums = [(6.96, 50.94), (6.78, 51.23), (7.00, 51.44), (7.63, 51.96), (7.13, 50.71),  # Ludwig, K20, Folkwang, LWL, Kunstmuseum Bonn
               (8.54, 52.02), (7.47, 51.51), (6.56, 51.33), (6.09, 50.78), (6.77, 51.43)]  # Kunsthalle Bielefeld, Ostwall, Krefeld, Ludwig Forum, Lehmbruck

    def p(lon, lat):
        return 10 + (lon - 5.85) * 0.62 / 2.3 * 80 * 1.05, 10 + (52.56 - lat) / 2.3 * 80

    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in (p(*b) for b in border)) + " Z"
    dots = "".join(f'<circle class="ember__dot" cx="{x:.1f}" cy="{y:.1f}" r="2.6"/>' for x, y in (p(*m) for m in museums))
    return f'<path pathLength="1" d="{d}"/>{dots}'


def ember_icon(service):
    if service == "localization":  # a manuscript grid (genkō yōshi), with a few strokes written into it
        cols = "".join(f'<path pathLength="1" d="M{x} 18 V82"/>' for x in (34, 50, 66))
        rows = "".join(f'<path pathLength="1" d="M18 {y} H82"/>' for y in (34, 50, 66))
        ink = ('<path pathLength="1" class="ember__ink" d="M74 22 v8 M74 38 v8 M58 22 v8 M58 38 v6 M58 54 v8"/>')
        body = f'<rect pathLength="1" x="18" y="18" width="64" height="64"/>{cols}{rows}{ink}'
    elif service == "institutions":  # a floor plan; one room has a piece in it
        body = ('<rect pathLength="1" x="16" y="20" width="68" height="60"/>'
                '<path pathLength="1" d="M48 20 V40 M48 52 V80 M16 52 H34 M42 52 H48 M48 44 H70 M78 44 H84"/>'
                '<circle class="ember__dot" cx="66" cy="64" r="5"/>')
    elif service == "games":  # a fine grid with a playhead
        lines = "".join(f'<path pathLength="1" d="M{v} 20 V80"/>' for v in range(28, 80, 8))
        lines += "".join(f'<path pathLength="1" d="M20 {v} H80"/>' for v in range(32, 80, 12))
        body = (f'<rect pathLength="1" x="20" y="20" width="60" height="60"/>{lines}'
                '<rect class="ember__playhead" x="19" y="16" width="4" height="68"/>')
    else:  # web: the NRW map with museums lit up
        body = _nrw()
    return f'<svg class="ember__icon" viewBox="0 0 100 100" aria-hidden="true" focusable="false">{body}</svg>'


def ember_field(lang, depth):
    items = []
    for s in ("localization", "institutions", "games", "web"):
        x, y, mx, my = EMBER_POS[s]
        items.append(f'<li class="ember__item" data-service="{s}" style="--x:{x}%;--y:{y}%;--mx:{mx}%;--my:{my}%">'
                     f'<a href="{href(lang, s, depth)}"><span class="ember__sq">{ember_icon(s)}</span>'
                     f'<span class="ember__label">{e(UI[lang]["nav"][s])}</span></a></li>')
    return f'<ul class="ember__field">{"".join(items)}</ul>'


# Decides before the first paint whether the opening plays (no flash of the wrong state). Plays when the
# visitor comes from outside the site; inside the site, or with reduced motion, the last state shows at
# once. Nothing is stored on the visitor's device.
EMBER_HEAD = ("<script>(function(){var d=document.documentElement,p=!matchMedia('(prefers-reduced-motion: reduce)').matches;"
              "try{if(document.referrer&&new URL(document.referrer).host===location.host)p=false}catch(x){}"
              "d.classList.add(p?'ember-play':'ember-final')})()</script>")


def home(lang, sizes, depth):
    h = SITE_HOME[lang]
    trans = (f'{TODO}<p class="gewerbe__trans">{e(h["trans"])}</p>' if h["trans"] else "")
    parts = [TODO,
             f'<section class="prompt prompt--gewerbe" aria-labelledby="gewerbe">'
             f'<div class="prompt__meta"><span>{e(h["meta"])}</span><span>Haus Tacorari</span></div>'
             f'<div class="prompt__box"><span class="prompt__caret" aria-hidden="true">&gt;</span>'
             f'<div><div class="gewerbe-wrap"><h1 class="prompt__line gewerbe" id="gewerbe" lang="de">{GEWERBE}</h1>'
             f'{ember_field(lang, depth)}</div>{trans}</div></div></section>',
             f'<h2 class="section-title">{e(h["services_title"])}</h2>',
             '<ul class="services">'
             + "".join(f'<li><a href="{href(lang, s, depth)}"><h3 class="services__name">{e(UI[lang]["nav"][s])}</h3>'
                       f'<p>{e(SERVICES[s][lang])}</p><span class="services__go" aria-hidden="true">&rarr;</span></a></li>'
                       for s in ("localization", "institutions", "games", "web"))
             + "</ul>",
             f'<h2 class="section-title">{e(h["games_title"])}</h2>',
             mini_games(lang, sizes, depth),
             f'<p class="more"><a href="{href(lang, "games", depth)}">{e(h["games_all"])} &rarr;</a></p>',
             mail_block(h["contact"], h["contact_title"]),
             elsewhere(lang, h["elsewhere_title"]),
             f'<section class="titlecard" aria-label="Salon der Glut"><img class="titlecard__mark" src="{rel(depth)}assets/mark-512.png" width="512" height="512" alt="">'
             f'<p class="titlecard__name" lang="de">Salon der Glut</p><p class="titlecard__studio">{e(h["studio"])}</p></section>']
    return "\n".join(parts)


def copy(paragraphs, cls="copy"):
    return f'<div class="{cls}">' + "".join(f"<p>{e(p)}</p>" for p in paragraphs) + "</div>"


def points(items):
    return '<div class="copy"><ul class="points">' + "".join(f"<li><strong>{e(a)}</strong>{e(b)}</li>" for a, b in items) + "</ul></div>"


def localization(lang, depth):
    t = LOCALIZATION[lang]
    return "\n".join([
        TODO,
        prompt(lang, t["line"], date=BIZ_UPDATED),
        copy(t["body"] + [t["bio"]], "copy copy--lead"),
        points(t["points"]),
        f'<h2 class="section-title">{e(t["steps_title"])}</h2>',
        '<ol class="steps">' + "".join(f"<li>{e(s)}</li>" for s in t["steps"]) + "</ol>",
        mail_block(t["contact"]),
    ])


def institutions(lang, depth):
    t = INSTITUTIONS[lang]
    return "\n".join([
        TODO,
        prompt(lang, t["line"], date=BIZ_UPDATED),
        copy(t["body"], "copy copy--lead"),
        f'<div class="copy"><p>{e(t["sample"])}</p><p><a class="root__go" href="{href(lang, "web", depth)}">{e(t["sample_link"])} &rarr;</a></p></div>',
        mail_block(t["contact"]),
    ])


def web(lang, depth):
    t = WEB[lang]
    cards = "".join(f'<li class="webcard"><h2 class="webcard__name">{e(name)}</h2><p class="webcard__status">{e(status)}</p>'
                    + "".join(f"<p>{e(p)}</p>" for p in text)
                    + (f'<p><a href="{href(lang, "nrw_museums", depth)}">{e(nrw_pages.STRINGS[lang]["title"])} &rarr;</a></p>' if PUBLISH_NRW else '')
                    + '</li>'
                    for name, status, text in t["cards"])
    return "\n".join([
        TODO,
        prompt(lang, t["line"], date=BIZ_UPDATED),
        copy(t["body"], "copy copy--lead"),
        f'<ul class="webcards">{cards}</ul>',
    ])


def game(lang, g, sizes, depth):
    u = UI[lang]
    G = GAMES[g]
    t = G[lang]
    pix = " pixel" if G["pixel"] else ""
    parts = [prompt(lang, t["line"]),
             f'<figure class="shot{pix}">{img(sizes, depth, G["header"], t["caption"], lazy=False)}<figcaption>{e(t["caption"])}</figcaption></figure>',
             '<div class="copy">' + f'<p class="kind">{e(t["kind"])}</p>' + "".join(f"<p>{e(p)}</p>" for p in t["body"])
             + '<ul class="points">' + "".join(f"<li><strong>{e(a)}</strong>{e(b)}</li>" for a, b in t["points"]) + "</ul></div>"]
    if "play" in t:
        parts.append(play_button(t))
    if "video" in G:
        url, poster = G["video"][lang]
        parts.append(f'<figure class="trailer"><a href="{url}">{img(sizes, depth, poster, t["video_caption"])}'
                     f'<span class="trailer__play" aria-hidden="true"></span></a>'
                     f'<figcaption>{YT_ICON}{e(t["video_caption"])}</figcaption></figure>')
    for name, cap in zip(G["grid"], t["grid_captions"]):
        if name == G["header"]:
            continue
        parts.append(f'<figure class="shot{pix}">{img(sizes, depth, name, cap)}<figcaption>{e(cap)}</figcaption></figure>')
    parts.append(f'<section class="channel"><p>{e(u["channel_text"])}</p>'
                 f'<a class="button" href="{YOUTUBE}">{YT_ICON}{e(u["channel_button"])}</a></section>')
    parts.append(shop(u))
    parts.append(support(u))
    parts.append(f'<section class="titlecard" aria-label="{e(t["title"])}"><p class="titlecard__name">{e(t["title"])}</p>'
                 f'<p class="titlecard__studio">Haus Tacorari</p><p class="titlecard__note">{e(t.get("status", u["dev"]))}</p></section>')
    return "\n".join(parts)


def about(lang, sizes, depth):
    u = UI[lang]
    a = ABOUT[lang]
    parts = ([TODO] if lang == "de" else []) + [prompt(lang, a["line"], date=ABOUT_UPDATED),
             '<div class="copy copy--lead">' + "".join(f"<p>{e(p)}</p>" for p in a["body"]) + "</div>",
             f'<h2 class="section-title">{e(a["roots_title"])}</h2>']
    for i, (word, g, pic, cap, text) in enumerate(a["roots"]):
        G = GAMES[g]
        t = G[lang]
        pix = " pixel" if G["pixel"] and pic != "oribe_03_stack.jpg" else ""
        parts.append(
            f'<article class="root"><h3 class="root__word">{e(word)}</h3><div class="root__body">'
            f'<figure class="shot{pix}">{img(sizes, depth, pic, t["grid_captions"][0] if pic == G["grid"][0] else t["caption"], lazy=i > 0)}'
            f'<figcaption>{e(cap)}</figcaption></figure>'
            f'<p class="root__text">{e(text)}</p>'
            f'<a class="root__go" href="{href(lang, g, depth)}">{e(t["title"])} &rarr;</a></div></article>')
    parts.append(f'<h2 class="section-title">{e(a["work_title"])}</h2>'
                 '<div class="copy"><ul class="points">'
                 + "".join(f"<li><strong>{e(x)}</strong>{e(y)}</li>" for x, y in a["work"]) + "</ul></div>")
    parts.append(f'<section class="channel"><p>{e(a["contact"])}</p>'
                 f'<a class="button" href="mailto:{MAIL}">{MAIL_ICON}{MAIL}</a></section>')
    parts.append(f'<section class="channel"><p>{e(u["channel_text"])}</p>'
                 f'<a class="button" href="{YOUTUBE}">{YT_ICON}{e(u["channel_button"])}</a></section>')
    sub = f'<p class="titlecard__studio">{e(a["name_sub"])}</p>' if a["name_sub"] else ""
    parts.append(f'<section class="titlecard" aria-label="{e(a["name"])}"><p class="titlecard__name">{e(a["name"])}</p>'
                 f'{sub}' + (f'<p class="titlecard__note">{e(a["note"])}</p>' if a["note"] else '') + '</section>')
    return "\n".join(parts)


def privacy(lang):
    title = UI[lang]["privacy"]
    return prompt(lang, title) + f'<div class="legal">{PRIVACY[lang]}</div>'


def impressum(lang):
    return prompt(lang, "Impressum") + f'<div class="legal">{IMPRESSUM[lang]}</div>'


def main():
    sizes = web_images()
    facilities = nrw_pages.load() if PUBLISH_NRW else []
    detail_pages = {"nrw_" + r["id"]: r for r in facilities}
    for key, record in detail_pages.items():
        PATH[key] = "web/nrw-museums/places/" + record["id"] + "/"
        PARENT[key] = "web"
    count = 0
    for lang in LANGS:
        for page in PAGES + list(detail_pages):
            if lang not in avail(page):
                continue
            depth = depth_of(lang, page)
            if page == "home":
                h = SITE_HOME[lang]
                title, desc, body = h["title"], h["desc"], home(lang, sizes, depth)
            elif page == "nrw_museums":
                t = nrw_pages.STRINGS[lang]
                title, desc, body = t["title"], t["intro"], nrw_pages.listing(lang, depth, prompt)
            elif page in detail_pages:
                record = detail_pages[page]
                title = record["name"]
                desc = record["name"] + " · " + record["city"] + ". " + nrw_pages.STRINGS[lang]["intro"]
                body = nrw_pages.detail(record, lang, depth, prompt, MAIL)
            elif page == "games":
                title, desc, body = HOME[lang]["title"], HOME[lang]["reply"], games_page(lang, sizes, depth)
            elif page in ("localization", "institutions", "web"):
                t = {"localization": LOCALIZATION, "institutions": INSTITUTIONS, "web": WEB}[page][lang]
                render = {"localization": localization, "institutions": institutions, "web": web}[page]
                title, desc, body = t["title"], t["desc"], render(lang, depth)
            elif page == "impressum":
                title, desc, body = "Impressum", "Impressum | Salon der Glut", impressum(lang)
            elif page == "about":
                a = ABOUT[lang]
                title, desc, body = a["title"], a["desc"], about(lang, sizes, depth)
            elif page == "privacy":
                title, desc, body = UI[lang]["privacy"], UI[lang]["privacy"] + " | Salon der Glut", privacy(lang)
            else:
                t = GAMES[page][lang]
                title, desc, body = t["title"], t["caption"] + " " + t["body"][0], game(lang, page, sizes, depth)
            folder = os.path.join(ROOT, PREFIX[lang], PATH[page])
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "index.html"), "w", encoding="utf-8", newline="\n") as f:
                if page == "nrw_museums" or page in detail_pages:
                    f.write(nrw_pages.shell(lang, depth, title, desc, body, absolute(lang, page),
                                            {L: absolute(L, page) for L in LANGS}, MAIL))
                else:
                    f.write(shell(lang, page, depth, title, desc, body))
            count += 1
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    urls = [absolute(lang, page) for page in PAGES + list(detail_pages) for lang in avail(page)]
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                + "".join("<url><loc>" + e(url) + "</loc></url>" for url in urls) + "</urlset>\n")
    not_found = '<h1>404</h1><p lang="de">Diese Seite wurde nicht gefunden.</p><p lang="en">This page could not be found.</p><p lang="ja">ページが見つかりません。</p>'
    if PUBLISH_NRW:
        not_found += ''.join(f'<p><a href="/{PREFIX[lang]}web/nrw-museums/">{e(nrw_pages.STRINGS[lang]["title"])}</a></p>' for lang in LANGS)
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8") as f:
        f.write(shell("de", "nrw_museums" if PUBLISH_NRW else "web", 0, "404", "Seite nicht gefunden", not_found).replace('<head>', '<head><base href="/"><meta name="robots" content="noindex">'))
    print("wrote", count, "pages")


if __name__ == "__main__":
    main()
