# -*- coding: utf-8 -*-
"""Regenerate the static localized homepages: python3 scripts/build-homepages.py."""
import json, re, html, hashlib
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
BASE = 'https://puzzle.kostin.app'
APPLE = 'https://apps.apple.com/us/app/puzzle-garden-little-worlds/id6800304304'
GOOGLE = 'https://play.google.com/store/apps/details?id=com.kostin.puzzle'
# Every locale uses the same ordered content keys; HTML is generated ahead of time.
keys = 'name|title|intro|demo|instructions|replay|done|invitation|app|apptext|feature1|body1|feature2|body2|feature3|body3|faq|q1|a1|q2|a2|q3|a3|fallback|alt|piece|slot|selected|placed|progress|retry|languages'.split('|')
rows = {
'en': '''English|Picture puzzles for little explorers|Try a free monkey puzzle with 16 pieces. Puzzle Garden is a picture puzzle game for children ages 3–7.|Play the monkey puzzle|Drag a piece onto its matching space, or select a piece and then select a space. Follow the faded picture.|Play again|You did it! All 16 pieces are in place.|Discover more puzzles in the app.|More little worlds to explore|Continue with Puzzle Garden on iPhone, iPad, and Android.|Choose your challenge|The app offers 4, 6, 9, or 16 pieces.|Play offline|The app’s puzzle pictures are bundled for offline play.|Make it your own|Choose a picture guide and straight or jigsaw edges in the app.|Questions from parents|Is this demo free?|Yes. Play this monkey puzzle here without payment, an account, or a timer.|How does the picture guide work?|A faint picture shows where the 16 square pieces belong. Correct pieces stay in place.|What is available in the app?|Puzzle Garden includes 200 pictures in ten categories, with different piece counts and optional picture guides.|The interactive puzzle needs JavaScript and a loaded image. You can still explore the app below.|A friendly monkey: the complete puzzle picture|Piece {n}|Space {n}|Piece {n} selected. Choose its matching space.|Piece {n} placed|{n} of 16 pieces placed.|Try another space. Your piece is still in the tray.|Languages''',
'es': '''Español|Puzles para pequeños exploradores|Prueba gratis un puzle de un mono de 16 piezas. Puzzle Garden es un juego de puzles para niños de 3 a 7 años.|Juega con el mono|Arrastra una pieza a su lugar o selecciona una pieza y después un espacio. Sigue la imagen tenue.|Volver a jugar|¡Lo lograste! Las 16 piezas están en su sitio.|Descubre más puzles en la app.|Más mundos por explorar|Sigue jugando con Puzzle Garden en iPhone, iPad y Android.|Elige tu reto|La app ofrece 4, 6, 9 o 16 piezas.|Juega sin conexión|Las imágenes de la app están incluidas para jugar sin conexión.|Juega a tu manera|Elige una imagen guía y bordes rectos o de puzle en la app.|Preguntas de las familias|¿Es gratis esta demo?|Sí. Juega aquí con el mono sin pagar, sin cuenta y sin límite de tiempo.|¿Cómo funciona la imagen guía?|Una imagen semitransparente indica dónde van las 16 piezas cuadradas. Las piezas correctas quedan fijas.|¿Qué incluye la app?|Puzzle Garden incluye 200 imágenes en diez categorías, con varios números de piezas y guías opcionales.|El puzle interactivo necesita JavaScript y que se cargue la imagen. Puedes explorar la app más abajo.|Un simpático mono: imagen completa del puzle|Pieza {n}|Espacio {n}|Pieza {n} seleccionada. Elige su espacio.|Pieza {n} colocada|{n} de 16 piezas colocadas.|Prueba otro espacio. La pieza sigue en la bandeja.|Idiomas''',
'fr': '''Français|Des puzzles pour les petits explorateurs|Essayez gratuitement un puzzle de singe de 16 pièces. Puzzle Garden est un jeu de puzzles pour les enfants de 3 à 7 ans.|Jouez au puzzle du singe|Faites glisser une pièce à sa place, ou sélectionnez une pièce puis une case. Suivez l’image estompée.|Rejouer|Bravo ! Les 16 pièces sont en place.|Découvrez d’autres puzzles dans l’application.|D’autres petits mondes à explorer|Continuez avec Puzzle Garden sur iPhone, iPad et Android.|Choisissez votre défi|L’application propose 4, 6, 9 ou 16 pièces.|Jouez hors ligne|Les images sont incluses dans l’application pour jouer hors ligne.|Jouez à votre façon|Choisissez une image guide et des bords droits ou de puzzle dans l’application.|Questions des parents|Cette démo est-elle gratuite ?|Oui. Jouez ici sans paiement, sans compte et sans chronomètre.|Comment fonctionne l’image guide ?|Une image estompée indique la place des 16 pièces carrées. Les pièces bien placées restent fixes.|Que propose l’application ?|Puzzle Garden comprend 200 images dans dix catégories, plusieurs nombres de pièces et des guides facultatifs.|Le puzzle interactif nécessite JavaScript et le chargement de l’image. Découvrez l’application ci-dessous.|Un singe sympathique : l’image complète du puzzle|Pièce {n}|Case {n}|Pièce {n} sélectionnée. Choisissez sa case.|Pièce {n} placée|{n} pièces sur 16 placées.|Essayez une autre case. La pièce reste dans le plateau.|Langues''',
'de': '''Deutsch|Bilderpuzzles für kleine Entdecker|Probiere kostenlos ein Affenpuzzle mit 16 Teilen. Puzzle Garden ist ein Bilderpuzzlespiel für Kinder von 3 bis 7 Jahren.|Spiele das Affenpuzzle|Ziehe ein Teil auf das passende Feld oder wähle erst ein Teil und dann ein Feld. Das blasse Bild hilft dir.|Noch einmal spielen|Geschafft! Alle 16 Teile sind am richtigen Platz.|Entdecke weitere Puzzles in der App.|Weitere kleine Welten entdecken|Spiele weiter mit Puzzle Garden auf iPhone, iPad und Android.|Wähle deine Herausforderung|Die App bietet 4, 6, 9 oder 16 Teile.|Offline spielen|Die Bilder sind in der App enthalten und offline verfügbar.|So, wie du möchtest|Wähle in der App eine Bildvorlage und gerade Kanten oder Puzzleformen.|Fragen von Eltern|Ist diese Demo kostenlos?|Ja. Spiele dieses Affenpuzzle ohne Bezahlung, Konto oder Zeitlimit.|Wie funktioniert die Bildvorlage?|Ein halbtransparentes Bild zeigt die Plätze der 16 quadratischen Teile. Richtig platzierte Teile bleiben liegen.|Was bietet die App?|Puzzle Garden enthält 200 Bilder in zehn Kategorien, verschiedene Teilezahlen und optionale Bildvorlagen.|Das interaktive Puzzle benötigt JavaScript und ein geladenes Bild. Entdecke unten die App.|Ein freundlicher Affe: das vollständige Puzzlebild|Teil {n}|Feld {n}|Teil {n} ausgewählt. Wähle das passende Feld.|Teil {n} platziert|{n} von 16 Teilen platziert.|Versuche ein anderes Feld. Das Teil bleibt in der Ablage.|Sprachen''',
'pt-BR': '''Português (Brasil)|Quebra-cabeças para pequenos exploradores|Experimente grátis um quebra-cabeça de macaco com 16 peças. Puzzle Garden é um jogo de imagens para crianças de 3 a 7 anos.|Monte o macaco|Arraste uma peça até o lugar certo ou selecione uma peça e depois um espaço. Siga a imagem suave.|Jogar novamente|Muito bem! Todas as 16 peças estão no lugar.|Descubra mais quebra-cabeças no aplicativo.|Mais pequenos mundos para explorar|Continue com Puzzle Garden no iPhone, iPad e Android.|Escolha seu desafio|O aplicativo oferece 4, 6, 9 ou 16 peças.|Jogue sem internet|As imagens estão incluídas no aplicativo para jogar sem conexão.|Jogue do seu jeito|Escolha uma imagem guia e bordas retas ou de encaixe no aplicativo.|Perguntas das famílias|Esta demonstração é gratuita?|Sim. Jogue aqui sem pagar, sem conta e sem cronômetro.|Como funciona a imagem guia?|Uma imagem semitransparente mostra onde colocar as 16 peças quadradas. As peças corretas ficam no lugar.|O que há no aplicativo?|Puzzle Garden inclui 200 imagens em dez categorias, diferentes quantidades de peças e guias opcionais.|O jogo interativo precisa de JavaScript e da imagem carregada. Conheça o aplicativo abaixo.|Um macaco simpático: a imagem completa do quebra-cabeça|Peça {n}|Espaço {n}|Peça {n} selecionada. Escolha o espaço correspondente.|Peça {n} colocada|{n} de 16 peças colocadas.|Tente outro espaço. A peça continua na bandeja.|Idiomas''',
'ru': '''Русский|Пазлы для маленьких исследователей|Попробуйте бесплатный пазл с обезьянкой из 16 деталей. Puzzle Garden — игра с картинками для детей 3–7 лет.|Соберите обезьянку|Перетащите деталь на её место или выберите деталь, а затем ячейку. Ориентируйтесь на полупрозрачную картинку.|Играть снова|Получилось! Все 16 деталей на месте.|Откройте больше пазлов в приложении.|Ещё больше маленьких миров|Продолжайте играть в Puzzle Garden на iPhone, iPad и Android.|Выберите сложность|В приложении есть пазлы из 4, 6, 9 или 16 деталей.|Играйте без интернета|Картинки включены в приложение и доступны без подключения.|Настройте игру|Выберите картинку-подсказку и прямые или фигурные края деталей.|Вопросы родителей|Эта демоверсия бесплатная?|Да. Собирайте обезьянку без оплаты, регистрации и таймера.|Как работает подсказка?|Полупрозрачная картинка показывает места 16 квадратных деталей. Правильно поставленные детали остаются на месте.|Что есть в приложении?|В Puzzle Garden 200 картинок в десяти категориях, разное число деталей и необязательные картинки-подсказки.|Для игры нужны JavaScript и загруженная картинка. Ниже можно узнать о приложении.|Дружелюбная обезьянка: полная картинка пазла|Деталь {n}|Ячейка {n}|Выбрана деталь {n}. Выберите подходящую ячейку.|Деталь {n} на месте|Собрано {n} из 16 деталей.|Попробуйте другую ячейку. Деталь осталась в лотке.|Языки''',
'be': '''Беларуская|Пазлы для маленькіх даследчыкаў|Паспрабуйце бясплатны пазл з малпачкай з 16 дэталяў. Puzzle Garden — гульня з малюнкамі для дзяцей 3–7 гадоў.|Збярыце малпачку|Перацягніце дэталь на яе месца або выберыце дэталь, а потым ячэйку. Арыентуйцеся на напаўпразрысты малюнак.|Гуляць зноў|Атрымалася! Усе 16 дэталяў на месцы.|Адкрыйце больш пазлаў у праграме.|Яшчэ больш маленькіх светаў|Працягвайце гуляць у Puzzle Garden на iPhone, iPad і Android.|Выберыце складанасць|У праграме ёсць пазлы з 4, 6, 9 або 16 дэталяў.|Гуляйце без інтэрнэту|Малюнкі ўваходзяць у праграму і даступныя без падключэння.|Наладзьце гульню|Выберыце малюнак-падказку і прамыя або фігурныя краі дэталяў.|Пытанні бацькоў|Гэтая дэманстрацыя бясплатная?|Так. Збірайце малпачку без аплаты, рэгістрацыі і таймера.|Як працуе падказка?|Напаўпразрысты малюнак паказвае месцы 16 квадратных дэталяў. Правільна пастаўленыя дэталі застаюцца на месцы.|Што ёсць у праграме?|У Puzzle Garden 200 малюнкаў у дзесяці катэгорыях, розная колькасць дэталяў і неабавязковыя падказкі.|Для гульні патрэбныя JavaScript і загружаны малюнак. Ніжэй можна даведацца пра праграму.|Прыязная малпачка: поўны малюнак пазла|Дэталь {n}|Ячэйка {n}|Выбрана дэталь {n}. Выберыце адпаведную ячэйку.|Дэталь {n} на месцы|Сабрана {n} з 16 дэталяў.|Паспрабуйце іншую ячэйку. Дэталь засталася ў латку.|Мовы''',
'zh-Hans': '''简体中文|小小探索家的图片拼图|免费试玩16块猴子拼图。Puzzle Garden 是适合3至7岁儿童的图片拼图游戏。|来拼小猴子|将拼块拖到对应位置，或先选择拼块，再选择空格。半透明图片会帮助你。|再玩一次|完成啦！16块拼图都已归位。|在应用中发现更多拼图。|探索更多小世界|在 iPhone、iPad 和 Android 上继续玩 Puzzle Garden。|选择挑战|应用提供4、6、9或16块拼图。|离线游玩|图片已内置于应用中，无需联网即可玩。|自由设置|在应用中选择图片提示，以及直边或拼图形状的边缘。|家长常见问题|试玩免费吗？|是的。在这里玩猴子拼图无需付费、注册，也没有计时限制。|图片提示如何使用？|半透明图片显示16块方形拼图的位置。正确放置的拼块会固定下来。|应用中有哪些内容？|Puzzle Garden 包含十大类别共200张图片，支持不同拼块数量和可选图片提示。|互动拼图需要启用 JavaScript 并加载图片。你仍可在下方了解应用。|一只友好的猴子：完整拼图图片|拼块 {n}|空格 {n}|已选择拼块 {n}。请选择对应空格。|拼块 {n} 已归位|已完成 {n} 块，共16块。|试试其他空格。拼块仍在托盘中。|语言''',
'ja': '''日本語|小さな探検家のための絵合わせパズル|16ピースのおさるのパズルを無料で体験。Puzzle Garden は3〜7歳のお子さま向けのパズルゲームです。|おさるのパズルで遊ぼう|ピースを正しい場所へドラッグするか、ピースを選んでからマスを選びましょう。薄い絵がヒントです。|もう一度遊ぶ|できた！16ピースが全部そろいました。|アプリでもっとたくさんのパズルを楽しもう。|もっと小さな世界を探検|iPhone、iPad、Android の Puzzle Garden で続きを楽しめます。|難しさを選ぼう|アプリでは4・6・9・16ピースから選べます。|オフラインで遊べる|絵はアプリに含まれているので、ネット接続なしで遊べます。|自分に合った設定|アプリでは絵のヒントや、直線の辺・ジグソー型の辺を選べます。|保護者の方へ|この体験版は無料ですか？|はい。支払いもアカウントも不要で、時間制限もありません。|絵のヒントはどのように使いますか？|半透明の絵が16個の四角いピースの場所を示します。正しく置いたピースは固定されます。|アプリには何がありますか？|Puzzle Garden には10カテゴリ・200枚の絵があり、ピース数や絵のヒントを選べます。|遊ぶには JavaScript と画像の読み込みが必要です。アプリの紹介は下でご覧いただけます。|かわいいおさる：パズルの完成図|ピース {n}|マス {n}|ピース {n} を選びました。合うマスを選んでください。|ピース {n} を置きました|16ピース中 {n} ピース完成。|別のマスを試してみよう。ピースはトレイにあります。|言語''',
'ko': '''한국어|꼬마 탐험가를 위한 그림 퍼즐|16조각 원숭이 퍼즐을 무료로 즐겨 보세요. Puzzle Garden은 3~7세 어린이를 위한 그림 퍼즐 게임입니다.|원숭이 퍼즐 맞추기|조각을 알맞은 칸으로 끌거나, 조각을 선택한 뒤 칸을 선택하세요. 흐릿한 그림을 따라 맞춰 보세요.|다시 하기|잘했어요! 16조각을 모두 맞췄어요.|앱에서 더 많은 퍼즐을 만나 보세요.|더 많은 작은 세상 탐험|iPhone, iPad, Android에서 Puzzle Garden을 계속 즐겨 보세요.|난이도 선택|앱에서 4, 6, 9, 16조각을 선택할 수 있어요.|오프라인으로 즐기기|그림이 앱에 포함되어 있어 인터넷 없이도 즐길 수 있어요.|나에게 맞는 설정|앱에서 그림 힌트와 직선 또는 직소 모양의 테두리를 선택하세요.|부모님을 위한 질문과 답변|이 체험판은 무료인가요?|네. 결제나 계정 없이 원숭이 퍼즐을 즐길 수 있으며 시간제한도 없어요.|그림 힌트는 어떻게 사용하나요?|반투명 그림이 정사각형 조각 16개의 위치를 보여 줍니다. 맞게 놓은 조각은 고정돼요.|앱에는 무엇이 있나요?|Puzzle Garden에는 10개 카테고리의 그림 200개가 있으며 조각 수와 그림 힌트를 선택할 수 있어요.|퍼즐을 즐기려면 JavaScript와 이미지 로딩이 필요해요. 아래에서 앱을 살펴보세요.|친근한 원숭이: 완성된 퍼즐 그림|조각 {n}|칸 {n}|조각 {n} 선택됨. 알맞은 칸을 선택하세요.|조각 {n} 배치됨|16조각 중 {n}조각 완성.|다른 칸을 선택해 보세요. 조각은 트레이에 있어요.|언어''',
'hi': '''हिन्दी|नन्हे खोजकर्ताओं के लिए चित्र पहेलियाँ|16 टुकड़ों वाली बंदर की पहेली मुफ़्त में खेलें। Puzzle Garden 3–7 साल के बच्चों के लिए चित्र पहेलियों का खेल है।|बंदर की पहेली खेलें|टुकड़े को सही जगह खींचें, या पहले टुकड़ा और फिर जगह चुनें। हल्की तस्वीर से मदद लें।|फिर से खेलें|शाबाश! सभी 16 टुकड़े सही जगह पर हैं।|ऐप में और पहेलियाँ खोजें।|और छोटी दुनियाएँ खोजें|iPhone, iPad और Android पर Puzzle Garden के साथ खेलना जारी रखें।|अपनी चुनौती चुनें|ऐप में 4, 6, 9 या 16 टुकड़े चुन सकते हैं।|बिना इंटरनेट खेलें|चित्र ऐप में शामिल हैं, इसलिए बिना इंटरनेट भी खेल सकते हैं।|अपने हिसाब से खेलें|ऐप में चित्र संकेत और सीधे या जिगसॉ आकार के किनारे चुनें।|माता-पिता के सवाल|क्या यह डेमो मुफ़्त है?|हाँ। यहाँ बिना भुगतान, खाते या टाइमर के बंदर की पहेली खेलें।|चित्र संकेत कैसे काम करता है?|हल्की तस्वीर 16 चौकोर टुकड़ों की जगह दिखाती है। सही रखे गए टुकड़े वहीं रहते हैं।|ऐप में क्या मिलता है?|Puzzle Garden में दस श्रेणियों में 200 चित्र, अलग-अलग टुकड़ों की संख्या और वैकल्पिक चित्र संकेत हैं।|खेलने के लिए JavaScript और चित्र का लोड होना ज़रूरी है। नीचे ऐप के बारे में जान सकते हैं।|एक प्यारा बंदर: पहेली का पूरा चित्र|टुकड़ा {n}|जगह {n}|टुकड़ा {n} चुना गया। उसकी सही जगह चुनें।|टुकड़ा {n} रखा गया|16 में से {n} टुकड़े रखे गए।|दूसरी जगह आज़माएँ। टुकड़ा अभी ट्रे में है।|भाषाएँ''',
 'tr': '''Türkçe|Küçük kâşifler için resimli yapbozlar|16 parçalı maymun yapbozunu ücretsiz deneyin. Puzzle Garden, 3–7 yaş çocuklar için bir resimli yapboz oyunudur.|Maymun yapbozunu oyna|Parçayı doğru yere sürükle veya önce parçayı, sonra bir alanı seç. Soluk resmi takip et.|Yeniden oyna|Başardın! 16 parçanın hepsi yerinde.|Uygulamada daha fazla yapboz keşfet.|Keşfedilecek daha çok küçük dünya|iPhone, iPad ve Android’de Puzzle Garden ile devam edin.|Zorluğu seç|Uygulamada 4, 6, 9 veya 16 parça seçilebilir.|Çevrimdışı oyna|Resimler uygulamaya dahildir; internet olmadan oynanabilir.|Kendine göre ayarla|Uygulamada resim ipucunu ve düz ya da yapboz biçimli kenarları seçin.|Ebeveynlerin soruları|Bu demo ücretsiz mi?|Evet. Bu maymun yapbozunu ödeme, hesap veya süre sınırı olmadan oynayın.|Resim ipucu nasıl çalışır?|Yarı saydam resim, 16 kare parçanın yerini gösterir. Doğru yerleştirilen parçalar sabit kalır.|Uygulamada neler var?|Puzzle Garden on kategoride 200 resim, farklı parça sayıları ve isteğe bağlı resim ipuçları içerir.|Oynamak için JavaScript ve resmin yüklenmesi gerekir. Aşağıdan uygulamayı keşfedebilirsiniz.|Sevimli bir maymun: yapbozun tamamlanmış resmi|Parça {n}|Alan {n}|Parça {n} seçildi. Eşleşen alanı seç.|Parça {n} yerleştirildi|16 parçadan {n} tanesi yerleştirildi.|Başka bir alan dene. Parçan hâlâ tepside.|Diller''',
'pl': '''Polski|Układanki dla małych odkrywców|Wypróbuj bezpłatną układankę z małpką z 16 elementów. Puzzle Garden to gra obrazkowa dla dzieci w wieku 3–7 lat.|Ułóż małpkę|Przeciągnij element na właściwe miejsce albo wybierz element, a potem pole. Skorzystaj z półprzezroczystego obrazka.|Zagraj ponownie|Udało się! Wszystkie 16 elementów jest na miejscu.|Odkryj więcej układanek w aplikacji.|Więcej małych światów do odkrycia|Graj dalej w Puzzle Garden na iPhonie, iPadzie i Androidzie.|Wybierz wyzwanie|Aplikacja oferuje 4, 6, 9 lub 16 elementów.|Graj bez internetu|Obrazki są dołączone do aplikacji, więc można grać offline.|Graj po swojemu|W aplikacji wybierz obrazek pomocniczy oraz proste lub zazębiające się krawędzie.|Pytania rodziców|Czy ta wersja demonstracyjna jest bezpłatna?|Tak. Układaj małpkę bez opłat, konta i limitu czasu.|Jak działa obrazek pomocniczy?|Półprzezroczysty obrazek wskazuje miejsca 16 kwadratowych elementów. Poprawnie ułożone elementy pozostają na miejscu.|Co zawiera aplikacja?|Puzzle Garden zawiera 200 obrazków w dziesięciu kategoriach, różne liczby elementów i opcjonalne obrazki pomocnicze.|Gra wymaga JavaScript i załadowania obrazka. Poniżej możesz poznać aplikację.|Przyjazna małpka: pełny obrazek układanki|Element {n}|Pole {n}|Wybrano element {n}. Wybierz pasujące pole.|Element {n} ułożony|Ułożono {n} z 16 elementów.|Spróbuj innego pola. Element nadal jest na tacy.|Języki'''
}
data = {}
for locale, row in rows.items():
    values = row.split('|')
    assert len(values) == len(keys), (locale, len(values), len(keys))
    data[locale] = dict(zip(keys, values))
style_version = hashlib.sha256((ROOT / 'css/styles.css').read_bytes()).hexdigest()[:10]
home_version = hashlib.sha256((ROOT / 'css/home.css').read_bytes()).hexdigest()[:10]
def url(locale): return BASE + ('/' if locale == 'en' else f'/{locale}/')
def esc(s): return html.escape(s, quote=True)
def language_switcher(locale, page):
    prefix = '' if locale == 'en' else '../'
    links = []
    for code, item in data.items():
        target = prefix + ('' if code == 'en' else code + '/') + page
        current = ' aria-current="page"' if code == locale else ''
        links.append(f'<a href="{target}" lang="{code}" hreflang="{code}"{current}>{esc(item["name"])}</a>')
    label = esc(data[locale]['languages'])
    return f'<details class="language-switcher"><summary aria-label="{label}: {esc(data[locale]["name"])}"><span lang="{locale}">{esc(data[locale]["name"])}</span></summary><nav aria-label="{label}">{" ".join(links)}</nav></details>'

for locale, d in data.items():
    path = ROOT / ('index.html' if locale == 'en' else f'{locale}/index.html')
    old = path.read_text()
    legal = []
    for slug in ['privacy-policy', 'terms-of-use', 'support']:
        label = re.search(rf'href="{slug}\.html">([^<]+)', old).group(1)
        legal.append(f'<a href="{slug}.html">{label}</a>')
    prefix = '' if locale == 'en' else '../'
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{code}" href="{url(code)}">' for code in data)
    schema = {'@context':'https://schema.org','@graph':[
        {'@type':'WebSite','@id':BASE+'/#website','url':BASE+'/','name':'Puzzle Garden','inLanguage':list(data)},
        {'@type':'SoftwareApplication','@id':BASE+'/#app','name':'Puzzle Garden','applicationCategory':'GameApplication','operatingSystem':'iOS, iPadOS, Android','url':url(locale),'image':BASE+'/img/icon.png','description':d['intro'],'downloadUrl':[APPLE,GOOGLE],'author':{'@type':'Person','name':'Mikhail Kostin','url':'https://kostin.app/'}}]}
    strings = {k:d[k] for k in ['instructions','done','piece','slot','selected','placed','progress','retry']}
    features = ''.join(f'<article><h3>{esc(d[f"feature{i}"])}</h3><p>{esc(d[f"body{i}"])}</p></article>' for i in range(1,4))
    faq = ''.join(f'<details><summary>{esc(d[f"q{i}"])}</summary><p>{esc(d[f"a{i}"])}</p></details>' for i in range(1,4))
    path.write_text(f'''<!doctype html>
<html lang="{locale}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(d['title'])} | Puzzle Garden</title>
<meta name="description" content="{esc(d['intro'])}">
<link rel="canonical" href="{url(locale)}">
{alternates}
<link rel="alternate" hreflang="x-default" href="{BASE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(d['title'])} | Puzzle Garden">
<meta property="og:description" content="{esc(d['intro'])}">
<meta property="og:url" content="{url(locale)}">
<meta property="og:image" content="{BASE}/img/monkey.jpg">
<meta property="og:image:alt" content="{esc(d['alt'])}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{prefix}img/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{prefix}img/icon.png">
<link rel="stylesheet" href="{prefix}css/styles.css?v={style_version}">
<link rel="stylesheet" href="{prefix}css/home.css?v={home_version}">
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
<script id="game-strings" type="application/json">{json.dumps(strings, ensure_ascii=False)}</script>
<script src="{prefix}js/puzzle.js" defer></script>
</head>
<body class="home">
<div class="page">
<header class="site-header"><a href="index.html"><img class="app-icon" src="{prefix}img/icon.png" width="68" height="68" alt="Puzzle Garden"></a><div class="brand"><strong>Puzzle Garden</strong><span>{esc(d['title'])}</span></div>{language_switcher(locale, "index.html")}</header>
<main>
<section class="intro"><p class="eyebrow">PUZZLE GARDEN</p><h1>{esc(d['title'])}</h1><p>{esc(d['intro'])}</p></section>
<section data-puzzle data-image="{prefix}img/monkey.webp" aria-labelledby="demo-title">
<div class="game-heading"><h2 id="demo-title">{esc(d['demo'])}</h2></div>
<p id="instructions">{esc(d['instructions'])}</p>
<div class="fallback"><img src="{prefix}img/monkey.webp" alt="{esc(d['alt'])}" width="960" height="960" fetchpriority="high"><p>{esc(d['fallback'])}</p></div>
<div class="game-ui" hidden>
<div class="progress-row"><progress max="16" value="0" aria-label="{esc(d['demo'])}"></progress><span class="count">0 / 16</span></div>
<div class="game-layout"><div class="board" role="group" aria-label="{esc(d['demo'])}" aria-describedby="instructions"></div><div class="tray" role="group" aria-label="{esc(d['piece'].replace('{n}', '1–16'))}"></div></div>
<button type="button" class="replay">{esc(d['replay'])}</button>
<p class="game-status" role="status" aria-live="polite" aria-atomic="true"></p>
<div class="completion" hidden><strong>{esc(d['done'])}</strong><p><a href="#app">{esc(d['invitation'])}</a></p></div>
</div></section>
<section class="features" id="app"><h2>{esc(d['app'])}</h2><p>{esc(d['apptext'])}</p><div class="feature-grid">{features}</div><div class="downloads"><a class="button" href="{APPLE}"><img src="{prefix}img/apple-logo.svg" alt="" width="24" height="24"><span>App Store</span></a><a class="button" href="{GOOGLE}"><img src="{prefix}img/google-play-logo.svg" alt="" width="24" height="24"><span>Google Play</span></a></div></section>
<section class="faq"><h2>{esc(d['faq'])}</h2>{faq}</section>
</main>
<footer><p>© 2026 Mikhail Kostin · Puzzle Garden</p><nav class="legal-links">{' '.join(legal)} <a href="mailto:support@kostin.app">support@kostin.app</a></nav></footer>
</div>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "15ba43d4ea604ecfaee5a3f79310fc9f"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
''')
# Replace only the header switcher; preserve legal/support copy byte-for-byte.
for locale in data:
    directory = ROOT if locale == 'en' else ROOT / locale
    for page in ['privacy-policy.html', 'terms-of-use.html', 'support.html']:
        path = directory / page
        original = path.read_text()
        updated, count = re.subn(
            r'<div class="locale-selector">.*?</div>|<details class="language-switcher">.*?</details>',
            lambda _: language_switcher(locale, page), original, flags=re.S)
        assert count == 1, f'Expected one switcher in {path}'
        updated = re.sub(r'(href="(?:\.\./)?css/styles\.css)(?:\?v=[^" ]+)?"',
                         lambda m: m.group(1) + '?v=' + style_version + '"', updated)
        path.write_text(updated)

urls = []
for locale in data:
    urls.append(url(locale))
    urls.extend(url(locale)+slug+'.html' for slug in ['privacy-policy','terms-of-use','support'])
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{u}</loc></url>\n' for u in urls)+'</urlset>\n')
