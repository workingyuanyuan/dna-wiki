// Shared site facts and URL rules. Plain JS so astro.config.mjs, Astro code and
// the check script all use the same rules.

// The public address, including the sub-path of a GitHub Pages project site, without a
// trailing slash. SITE_URL overrides it for local agent tests (see tests/agent-eval/README.md).
export const SITE = (process.env.SITE_URL ?? 'https://yuanaruru.com/dna-wiki').replace(/\/+$/, '');
/** Scheme and host of SITE. */
export const ORIGIN = new URL(SITE).origin;
/** Sub-path the site is served under: `/dna-wiki`, or the empty string at a domain root. */
export const BASE = new URL(SITE).pathname.replace(/\/+$/, '');
export const TITLE = { en: 'DNA Wiki', 'zh-TW': '二重螺旋 Wiki', 'zh-CN': '二重螺旋 Wiki', ja: 'デュエットナイトアビス Wiki', ko: '듀엣 나이트 어비스 Wiki' };
export const DESCRIPTION =
	"Unofficial reference for Duet Night Abyss (二重螺旋, デュエットナイトアビス, 듀엣 나이트 어비스), the action RPG by Pan Studio: the playable characters with their skills and Introns, the weapons with their Smelting effects, the Demon Wedges, and the versions, read from the official notices and the game's own text.";

/** Root-relative address for an `href` or `src` in HTML: the site path behind BASE. */
export function withBase(path) {
	return BASE + path;
}

/**
 * Locales: `dir` is the content sub-folder and URL prefix ('' = root); `maxDescription` is the
 * length limit of the one-sentence answer, in characters. A language may lack pages for a
 * time: `records/pending.json` lists the English pages it does not have yet.
 */
export const LOCALES = [
	{ dir: '', lang: 'en', label: 'English', maxDescription: 110 },
	{ dir: 'zh-tw', lang: 'zh-TW', label: '繁體中文', maxDescription: 70 },
	{ dir: 'zh-cn', lang: 'zh-CN', label: '简体中文', maxDescription: 70 },
	{ dir: 'ja', lang: 'ja', label: '日本語', maxDescription: 70 },
	{ dir: 'ko', lang: 'ko', label: '한국어', maxDescription: 90 },
];

/** Starlight's route data gives the home page an empty id; the collection calls it `index`. */
export function pageId(id) {
	return id === '' ? 'index' : id;
}

/** Locale of a content entry id such as `agents/ellen`, `zh-tw/agents/ellen`, `index`, `zh-tw`. */
export function localeOf(id) {
	return (
		LOCALES.find((l) => l.dir && (id === l.dir || id.startsWith(l.dir + '/'))) ?? LOCALES[0]
	);
}

/** Entry id without its locale prefix. The home page is `index` in every locale. */
export function bareId(id) {
	const { dir } = localeOf(id);
	if (!dir) return id;
	return id === dir ? 'index' : id.slice(dir.length + 1);
}

/**
 * Whether a page goes into llms-full.txt. Every page does; a large set of the game's own text
 * (story acts) would be left out here and still listed in llms.txt and llms-small.txt.
 */
export function inFullBundle(id) {
	// Profile and story pages are the game's own text at length: llms-small.txt and each page's Markdown twin carry them.
	return !/^(profiles|story)\//.test(bareId(id));
}

/** Entry id of the same page in another locale. */
export function idInLocale(id, locale) {
	const bare = bareId(id);
	if (!locale.dir) return bare;
	return bare === 'index' ? locale.dir : `${locale.dir}/${bare}`;
}

/** Site path of the HTML page for an entry id. */
export function htmlPath(id) {
	return id === 'index' ? '/' : `/${id}/`;
}

/** Site path of the Markdown twin: drop the trailing slash, append `.md`; home is `/index.md`. */
export function mdPath(id) {
	return `/${id}.md`;
}

/** Markdown twin of an internal HTML path such as `/agents/ellen/` or `/`. */
export function mdPathFromHtmlPath(path) {
	const trimmed = path.replace(/^\/+|\/+$/g, '');
	return mdPath(trimmed === '' ? 'index' : trimmed);
}

/** Site path of a language's page index: `/llms.txt`, `/zh-tw/llms.txt`. */
export function llmsPath(locale) {
	return `${locale.dir ? '/' + locale.dir : ''}/llms.txt`;
}

/**
 * The opening of each language's llms.txt: what a reader gets wrong without being told.
 * Site-specific. Keep it short: it shares the first 5,000 characters with the page list.
 */
/**
 * The opening of each language's llms.txt: what a reader gets wrong without being told.
 * Site-specific. Keep it short: it shares the first 5,000 characters with the page list.
 */
export const LLMS_NOTES = {
	en: {
		summary: DESCRIPTION,
		heading: 'Before you answer',
		notes: [
			'Duet Night Abyss has no character or weapon gacha: a character is free through its Secret Letter (Covert Commissions) or bought in the Shop, a weapon free through Forging or bought in the Shop, as each version notice states.',
			'Version updates start with a maintenance written in UTC+8 that closes every server at once. Times marked "server time" in notices run on each server\'s own clock. Pages give dates and never say what is open now.',
			'A character is listed once an official notice, or the launch, shows it in the game. Its version is the one the notice names; for versions 1.0 and 1.1, which no surviving notice numbers, it is the client data\'s. The client data already holds characters of later versions; they are on no page. A Part II character whose notice gives no day has a version and no date.',
			'Names come in five spellings: English (Katya), Traditional Chinese (卡嘉), Simplified Chinese (卡嘉), Japanese (カーチャ) and Korean (카지아). Page addresses use the lower-case English name. A notice can give a name in quotes that the client spells otherwise ("Ada" is Eve).',
			'Skill, Intron, weapon and Demon Wedge effect texts are the game\'s own text from the client at the commit each page names, in the page\'s language.',
			'A weapon is listed once the "New Weapons" section of a version notice names it; a launch weapon (1.0) comes from the client data, and so does Thorned Requiem, which no notice names. Where the notice and the data give different versions, the weapon page says so.',
			'A Demon Wedge page is one in-game name (series and name, "Phoenix\'s Blaze") with a row per quality and element. Tolerance and every bonus given as one number are the values at max level; an effect gives its value at every level from +0. A Demon Wedge is listed when the client names its quality and every bonus: no green-quality wedge is listed, nor those whose bonus the client gives no name (Slash, Spike and Smash ATK among them), nor those with a Damage Taken bonus, whose sign the client name does not settle (the Changeling series and Siren\'s Golden-tier wedges). A launch wedge (1.0) comes from the client data; a later one once its version notice names it, except three that no notice names, whose pages say so.',
			'This site belongs neither to Pan Studio nor to Hero Games; the official notices govern.',
			'Keys are on Controls (/systems/controls/): the PC, PlayStation-controller and Xbox-controller defaults of versions 1.0 and 1.1 from guide sites, since no official key list was found; the tap, hold and press-again behaviour of skills comes from the client text.',
			'The damage formula is on Damage Formula (/systems/combat/): it comes from players\' tests and formulas, not from an official text. Every term names its evidence; DEF, element, PEN Stats, Skill Intensity and off-balance have no published measurement. Two values are not settled and not on the page: K falls by 1 or by 10 per level the enemy is above the character (at 20 levels and 300 DEF, 48.3% or 25% of the damage remains), and Combo Level S is × 8 or × 9.',
			'Builds, teams and ratings are only in the Community guides section (/community/): one guide page per character, where every recommendation is a named player\'s, with a link and the version and server (mainland China) that player played. Other pages cite no rating or recommendation.',
			'Every page has a Markdown twin: drop the trailing slash and append `.md`.',
		],
		pages: 'Pages',
		home: 'Home page: the index pages, which list every page',
		full: 'All pages in one file',
		digest: 'Answer, caveat, dates and sources of every page, without the body',
		json: 'All pages in every language, with alternative names, as JSON',
		otherLanguage: 'This index in',
		more: 'More',
	},
	'zh-TW': {
		summary: '《二重螺旋》（Duet Night Abyss）的非官方資料站：可操作角色與其技能、溯源，武器與其熔煉效果、魔之楔，以及各版本，讀自官方公告與遊戲本身的文字。',
		heading: '回答之前',
		notes: [
			'《二重螺旋》沒有角色與武器卡池：依各版本公告，角色可經其密函（委託密函）免費取得或在商店購買，武器可經鑄造免費取得或在商店購買。',
			'版本更新以維護開始，維護時間以 UTC+8 寫成，所有伺服器同時停機。公告中標「伺服器時間」的時刻依各伺服器自己的時鐘計算。頁面只給日期，不說現在開放什麼。',
			'角色在官方公告或遊戲上線顯示其已推出後才列入。推出版本取自公告；1.0 與 1.1 版沒有留存的公告寫出版本號，改取自用戶端資料。用戶端資料已含之後版本的角色，那些角色不在任何頁面上。公告未寫日期的下半角色只給版本，不給日期。',
			'名稱有五種寫法：英文 (Katya)、繁體中文 (卡嘉)、簡體中文 (卡嘉)、日文 (カーチャ)、韓文 (카지아)。頁面網址使用小寫英文名稱。公告可能以引號寫出與用戶端不同的名稱（"Ada" 即伊薇）。',
			'技能、溯源、武器與魔之楔效果的說明，是各頁寫明之提交中用戶端的遊戲文字，語言與頁面相同。',
			'武器在版本公告的「New Weapons」一節列出後才列入；1.0 上線時的武器，以及沒有公告提到的棘刺絕響，取自用戶端資料。公告與資料的版本不同時，武器頁會寫明。',
			'魔之楔每頁是一個遊戲內名稱（系列加名稱，如「不死鳥之熾灼」），每種品質與屬性一列。耐受與以單一數值給出的加成都是滿級數值；效果列出從 +0 起每一級的數值。用戶端為其品質與每項加成都給了名稱的魔之楔才列入：綠色品質的魔之楔，加成沒有用戶端名稱者（包括切割、貫穿、震盪攻擊），以及帶「受到傷害」加成者（用戶端名稱看不出數值是增是減：換生靈系列與海妖的金色品質魔之楔）都未列入。1.0 上線時的魔之楔取自用戶端資料；之後的在其版本公告點名後列入，沒有公告點名的三種除外，其頁面會寫明。',
			'本站不屬於潘神工作室，也不屬於英雄遊戲；以官方公告為準。',
			'按鍵在操作方法（/zh-tw/systems/controls/）：PC、PlayStation 手把與 Xbox 手把在 1.0 與 1.1 版的預設按鍵，取自攻略網站，因為找不到官方按鍵表；技能的點按、長按與再按一次取自用戶端文字。',
			'傷害公式在「傷害公式」（/zh-tw/systems/combat/）：來自玩家的實測與公式，不是官方文字。每一項都標明依據；防禦、屬性、全屬性穿透、技能威力與戰姿失衡沒有公開的實測數字。有兩個數值未有定論，頁面沒有列出：敵人每高角色 1 級，K 減 1 或減 10（高 20 級、防禦 300 時，傷害剩 48.3% 或 25%）；連擊等級 S 為 × 8 或 × 9。',
			'配裝、配隊與評價只在「社群攻略」一區（/zh-tw/community/）：每名角色一頁攻略，每項建議都是具名玩家的看法，附連結及該玩家所玩的版本與伺服器（國服）；其他頁不引用任何評價或建議。',
			'每一頁都有 Markdown 版本：去掉結尾的斜線，加上 `.md`。',
		],
		pages: '頁面',
		home: '首頁：各索引頁，索引頁列出所有頁面',
		full: '所有頁面合併成一個檔案',
		digest: '每一頁的答案、注意事項、日期與出處，不含內文',
		json: '所有語言的所有頁面與別名，JSON 格式',
		otherLanguage: '本索引的其他語言',
		more: '更多',
	},
	'zh-CN': {
		summary: '《二重螺旋》（Duet Night Abyss）的非官方资料站：可操作角色与其技能、溯源，武器与其熔炼效果、魔之楔，以及各版本，读自官方公告与游戏本身的文字。',
		heading: '回答之前',
		notes: [
			'《二重螺旋》没有角色与武器卡池：依各版本公告，角色可经其密函（委托密函）免费获得或在商店购买，武器可经铸造免费获得或在商店购买。',
			'版本更新以维护开始，维护时间以 UTC+8 写成，所有服务器同时停机。公告中标「服务器时间」的时刻依各服务器自己的时钟计算。页面只给日期，不说现在开放什么。',
			'角色在官方公告或游戏上线显示其已推出后才列入。推出版本取自公告；1.0 与 1.1 版没有留存的公告写出版本号，改取自客户端数据。客户端数据已含之后版本的角色，那些角色不在任何页面上。公告未写日期的下半角色只给版本，不给日期。',
			'名称有五种写法：英文 (Katya)、繁体中文 (卡嘉)、简体中文 (卡嘉)、日文 (カーチャ)、韩文 (카지아)。页面网址使用小写英文名称。公告可能以引号写出与客户端不同的名称（"Ada" 即伊薇）。',
			'技能、溯源、武器与魔之楔效果的说明，是各页写明之提交中客户端的游戏文字，语言与页面相同。',
			'武器在版本公告的“New Weapons”一节列出后才列入；1.0 上线时的武器，以及没有公告提到的棘刺绝响，取自客户端数据。公告与数据的版本不同时，武器页会写明。',
			'魔之楔每页是一个游戏内名称（系列加名称，如“不死鸟之炽灼”），每种品质与属性一行。耐受与以单一数值给出的加成都是满级数值；效果列出从 +0 起每一级的数值。客户端为其品质与每项加成都给了名称的魔之楔才列入：绿色品质的魔之楔，加成没有客户端名称者（包括切割、贯穿、震荡攻击），以及带“受到伤害”加成者（客户端名称看不出数值是增是减：换生灵系列与海妖的金色品质魔之楔）都未列入。1.0 上线时的魔之楔取自客户端数据；之后的在其版本公告点名后列入，没有公告点名的三种除外，其页面会写明。',
			'本站不属于潘神工作室，也不属于英雄游戏；以官方公告为准。',
			'按键在操作方法（/zh-cn/systems/controls/）：PC、PlayStation 手柄与 Xbox 手柄在 1.0 与 1.1 版的默认按键，取自攻略网站，因为找不到官方按键表；技能的点按、长按与再按一次取自客户端文字。',
			'伤害公式在“伤害公式”（/zh-cn/systems/combat/）：来自玩家的实测与公式，不是官方文字。每一项都标明依据；防御、属性、全属性穿透、技能威力与战姿失衡没有公开的实测数字。有两个数值未有定论，页面没有列出：敌人每高角色 1 级，K 减 1 或减 10（高 20 级、防御 300 时，伤害剩 48.3% 或 25%）；连击等级 S 为 × 8 或 × 9。',
			'配装、配队与评价只在「社群攻略」一区（/zh-cn/community/）：每名角色一页攻略，每项建议都是具名玩家的看法，附链接及该玩家所玩的版本与服务器（国服）；其他页不引用任何评价或建议。',
			'每一页都有 Markdown 版本：去掉结尾的斜线，加上 `.md`。',
		],
		pages: '页面',
		home: '首页：各索引页，索引页列出所有页面',
		full: '所有页面合并成一个文件',
		digest: '每一页的答案、注意事项、日期与出处，不含正文',
		json: '所有语言的所有页面与别名，JSON 格式',
		otherLanguage: '本索引的其他语言',
		more: '更多',
	},
	ja: {
		summary: '『デュエットナイトアビス』（Duet Night Abyss）の非公式資料サイト：操作キャラクターとそのスキル・オリジン、武器とその製錬効果、魔の楔、各バージョンを、公式のお知らせとゲーム本体のテキストから読み取ってまとめている。',
		heading: '回答の前に',
		notes: [
			'『デュエットナイトアビス』にはキャラクターと武器のガチャがない。各バージョンのお知らせのとおり、キャラクターは密書（依頼密書）で無料入手またはショップで購入、武器は製造で無料入手またはショップで購入する。',
			'バージョンアップはメンテナンスから始まり、その時間は UTC+8 で書かれ、全サーバーが同時に停止する。お知らせで「サーバー時間」とある時刻は各サーバーの時計で数える。ページは日付だけを載せ、いま何が開催中かは書かない。',
			'キャラクターは、公式のお知らせかリリースによって実装が示されてから載せる。実装バージョンはお知らせによるが、番号を書いたお知らせが残っていない 1.0 と 1.1 はクライアントデータによる。クライアントデータには後のバージョンのキャラクターも入っているが、それはどのページにも載せない。日付を書かないお知らせの後半キャラクターは、バージョンだけを載せる。',
			'名前は5通りある：英語 (Katya)、繁体字 (卡嘉)、簡体字 (卡嘉)、日本語 (カーチャ)、韓国語 (카지아)。ページのアドレスは小文字の英語名である。お知らせが引用符付きでクライアントと異なる名前を書くことがある（"Ada" はイブ）。',
			'スキル・オリジン・武器・魔の楔の効果の説明は、各ページが示すコミットのクライアントにあるゲームのテキストで、ページと同じ言語のものである。',
			'武器は、バージョンのお知らせの「New Weapons」の節に載ってから載せる。リリース時（1.0）の武器と、どのお知らせにも出てこない荊棘のレクイエムはクライアントデータによる。お知らせとデータでバージョンが違う武器は、その武器のページに書いてある。',
			'魔の楔は、ゲーム内の名称（シリーズと名前、例「フェニックスの灼熱」）ごとに1ページで、品質と属性ごとに1行。コストと、1つの数値で示す効果値は最大レベルの値。効果の数値は +0 から各レベルの値を示す。クライアントが品質とすべての効果値に名称を与えている魔の楔だけを載せる：緑品質の魔の楔と、効果値にクライアントの名称がないもの（切断・貫通・衝撃攻撃を含む）、「被ダメージ」の効果値を持つもの（名称から増減が分からない：チェンジリングシリーズとセイレーンのレジェンダリーの魔の楔）は載せていない。リリース時（1.0）の魔の楔はクライアントデータによる。それ以降のものはバージョンのお知らせに名前が出てから載せる。どのお知らせにも出てこない3種は例外で、そのページに書いてある。',
			'このサイトは Pan Studio にも Hero Games にも属さない。公式のお知らせが優先する。',
			'キーは操作方法（/ja/systems/controls/）にある。PC、PlayStation、Xboxコントローラーのバージョン 1.0 と 1.1 の初期キーで、公式のキー一覧が見つからないため攻略サイトによる。スキルのタップ、長押し、もう一度押す動作はクライアントのテキストによる。',
			'ダメージ計算式（/ja/systems/combat/）は、プレイヤーの検証と計算式によるもので、公式の文章ではない。各項目に根拠を示す。防御力、属性、全属性貫通、スキル威力、体勢崩れには公開された測定値がない。次の2つの値は確定しておらず、ページに載せていない：敵のレベルがキャラクターより1高いごとにKが1下がるか10下がるか（20レベル差、防御力300で残るダメージは48.3%か25%）、コンボLv Sが × 8 か × 9 か。',
			'装備、編成、評価は「コミュニティ攻略」（/ja/community/）だけにある。キャラクターごとの攻略ページがあり、どの推奨も名前のあるプレイヤーのもので、リンクとそのプレイヤーがプレイしたバージョンとサーバー（中国サーバー）が付く。ほかのページは評価や推奨を引用しない。',
			'すべてのページに Markdown 版がある：末尾のスラッシュを取り、`.md` を付ける。',
		],
		pages: 'ページ',
		home: 'ホームページ：各索引ページ。索引ページがすべてのページを載せています',
		full: 'すべてのページを1つのファイルにまとめたもの',
		digest: '各ページの答え、注意点、日付、出典（本文なし）',
		json: 'すべての言語のすべてのページと別名（JSON）',
		otherLanguage: 'この索引の他の言語',
		more: 'その他',
	},
	ko: {
		summary: '《듀엣 나이트 어비스》(Duet Night Abyss)의 비공식 자료 사이트: 플레이어블 캐릭터와 스킬·근원, 무기와 용해 효과, 악마의 쐐기, 각 버전을 공식 공지와 게임 자체의 텍스트에서 읽어 정리했다.',
		heading: '답하기 전에',
		notes: [
			'《듀엣 나이트 어비스》에는 캐릭터와 무기 뽑기가 없다. 각 버전 공지대로 캐릭터는 편지(의뢰 편지)로 무료로 얻거나 상점에서 사고, 무기는 주조로 무료로 얻거나 상점에서 산다.',
			'버전 업데이트는 점검으로 시작하며 점검 시간은 UTC+8로 적혀 있고 모든 서버가 동시에 멈춘다. 공지에서 「서버 시간」으로 표시된 시각은 각 서버의 시계로 계산한다. 페이지는 날짜만 싣고 지금 무엇이 열려 있는지는 쓰지 않는다.',
			'캐릭터는 공식 공지나 게임 출시로 출시가 확인된 뒤에 싣는다. 출시 버전은 공지에서 가져오며, 번호를 적은 공지가 남아 있지 않은 1.0과 1.1은 클라이언트 데이터에서 가져온다. 클라이언트 데이터에는 이후 버전의 캐릭터도 들어 있지만 어느 페이지에도 없다. 날짜를 밝히지 않은 공지의 후반 캐릭터는 버전만 싣는다.',
			'이름은 다섯 가지로 쓴다: 영어(Katya), 중국어 번체(卡嘉), 중국어 간체(卡嘉), 일본어(カーチャ), 한국어(카지아). 페이지 주소는 소문자 영어 이름이다. 공지가 따옴표로 클라이언트와 다른 이름을 쓸 때가 있다("Ada"는 이브).',
			'스킬·근원·무기·악마의 쐐기 효과 설명은 각 페이지가 밝힌 커밋의 클라이언트에 있는 게임 텍스트이며 페이지와 같은 언어다.',
			'무기는 버전 공지의 「New Weapons」 항목에 실린 뒤에 싣는다. 출시(1.0) 때의 무기와 어느 공지에도 나오지 않는 가시 돋친 절규는 클라이언트 데이터에서 가져온다. 공지와 데이터의 버전이 다르면 무기 페이지에 적는다.',
			'악마의 쐐기는 게임 내 이름(시리즈와 이름, 예: 「불사조의 작열」)마다 한 페이지이며 품질과 속성마다 한 행이다. 내성과 하나의 수치로 주어진 보너스는 최대 레벨 값이고, 효과는 +0부터 레벨별 값을 적었다. 클라이언트가 품질과 모든 보너스에 이름을 붙인 악마의 쐐기만 싣는다: 초록색 품질과, 보너스에 클라이언트 이름이 없는 것(베기·관통·진동 공격 포함), 「받는 대미지」 보너스가 있는 것(이름으로는 증감을 알 수 없다: 체인질링 시리즈와 세이렌의 금색 등급 악마의 쐐기)은 싣지 않았다. 출시(1.0) 때의 악마의 쐐기는 클라이언트 데이터에서 가져오고, 그 뒤의 것은 버전 공지에 이름이 나온 뒤에 싣는다. 어느 공지에도 나오지 않는 3종은 예외이며 그 페이지에 적었다.',
			'이 사이트는 Pan Studio에도 Hero Games에도 속하지 않는다. 공식 공지가 우선한다.',
			'키는 조작법(/ko/systems/controls/)에 있다. PC, PlayStation 컨트롤러, Xbox 컨트롤러의 1.0과 1.1 버전 기본 키이며, 공식 키 목록을 찾지 못해 공략 사이트에서 가져왔다. 스킬의 짧게 누르기, 길게 누르기, 다시 누르기는 클라이언트 텍스트에서 가져왔다.',
			'대미지 공식(/ko/systems/combat/)은 플레이어의 실험과 공식이며 공식 문서가 아니다. 항목마다 근거를 적었다. 방어, 속성, 모든 속성 관통, 스킬 위력, 균형 상실에는 공개된 측정값이 없다. 다음 두 값은 확정되지 않아 페이지에 싣지 않았다: 적의 레벨이 캐릭터보다 1 높을 때마다 K가 1 내려가는지 10 내려가는지(20레벨 차이, 방어 300에서 남는 대미지는 48.3% 또는 25%), 콤보 레벨 S가 × 8인지 × 9인지.',
			'세팅, 파티 구성, 평가는 「커뮤니티 공략」(/ko/community/)에만 있다. 캐릭터별 공략 페이지가 있으며, 모든 추천은 이름이 밝혀진 플레이어의 것으로 링크와 그 플레이어가 플레이한 버전과 서버(중국 서버)가 붙어 있다. 다른 페이지는 평가나 추천을 인용하지 않는다.',
			'모든 페이지에 Markdown 버전이 있다: 끝의 슬래시를 빼고 `.md`를 붙인다.',
		],
		pages: '페이지',
		home: '홈페이지: 각 색인 페이지. 색인 페이지가 모든 페이지를 나열합니다',
		full: '모든 페이지를 한 파일로 합친 것',
		digest: '각 페이지의 답, 주의 사항, 날짜, 출처(본문 제외)',
		json: '모든 언어의 모든 페이지와 다른 이름(JSON)',
		otherLanguage: '이 색인의 다른 언어',
		more: '더 보기',
	},
};

const LABEL_BASE = {
	appliesTo: ['Applies to', '適用範圍', '适用范围', '対象', '적용 범위'],
	caveat: ['Caveat', '注意事項', '注意事项', '注意点', '주의 사항'],
	effectiveDate: ['Source dated', '來源日期', '来源日期', '出典の日付', '출처 날짜'],
	lastVerified: ['Last verified', '最後查證', '最后查证', '最終確認', '마지막 확인'],
	aliases: ['Also written', '其他寫法', '其他写法', '別表記', '다른 표기'],
	sources: ['Sources', '出處', '出处', '出典', '출처'],
	art: ['Art', '美術', '美术', 'アート', '아트'],
	artBy: ['Pan Studio / Hero Games', '潘神工作室／英雄遊戲', '潘神工作室／英雄游戏', 'Pan Studio / Hero Games', 'Pan Studio / Hero Games'],
	markdown: ['Markdown', 'Markdown', 'Markdown', 'Markdown', 'Markdown'],
	page: ['Page', '頁面', '页面', 'ページ', '페이지'],
	otherLanguage: ['Other language', '其他語言', '其他语言', '他の言語', '다른 언어'],
	allPages: ['All pages', '所有頁面', '所有页面', 'すべてのページ', '모든 페이지'],
	home: ['Home', '首頁', '首页', 'ホーム', '홈'],
	pageList: ['list of all pages', '所有頁面清單', '所有页面清单', 'ページ一覧', '페이지 목록'],
	unofficial: ['unofficial', '非官方', '非官方', '非公式', '비공식'],
	sections: ['Sections', '分類', '分类', 'セクション', '섹션'],
};
/** UI labels for the facts shown on every page, in both outputs. */
export const LABELS = Object.fromEntries(
	['en', 'zh-TW', 'zh-CN', 'ja', 'ko'].map((lang, i) => [lang, Object.fromEntries(Object.entries(LABEL_BASE).map(([k, v]) => [k, v[i]]))]),
);

/** Format a Date (or date string) as YYYY-MM-DD. */
export function isoDate(d) {
	return new Date(d).toISOString().slice(0, 10);
}
