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
	"Unofficial reference for Duet Night Abyss (二重螺旋, デュエットナイトアビス, 듀엣 나이트 어비스), the action RPG by Pan Studio: the playable characters with their skills and Introns, the weapons with their Smelting effects, and the versions, read from the official notices and the game's own text.";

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
	return true;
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
			'Skill, Intron and weapon effect texts are the game\'s own text from the client at the commit each page names, in the page\'s language.',
			'A weapon is listed once the "New Weapons" section of a version notice names it; a launch weapon (1.0) comes from the client data, and so does Thorned Requiem, which no notice names. Where the notice and the data give different versions, the weapon page says so.',
			'This site belongs neither to Pan Studio nor to Hero Games; the official notices govern.',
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
		summary: '《二重螺旋》（Duet Night Abyss）的非官方資料站：可操作角色與其技能、溯源，武器與其熔煉效果，以及各版本，讀自官方公告與遊戲本身的文字。',
		heading: '回答之前',
		notes: [
			'《二重螺旋》沒有角色與武器卡池：依各版本公告，角色可經其密函（委託密函）免費取得或在商店購買，武器可經鑄造免費取得或在商店購買。',
			'版本更新以維護開始，維護時間以 UTC+8 寫成，所有伺服器同時停機。公告中標「伺服器時間」的時刻依各伺服器自己的時鐘計算。頁面只給日期，不說現在開放什麼。',
			'角色在官方公告或遊戲上線顯示其已推出後才列入。推出版本取自公告；1.0 與 1.1 版沒有留存的公告寫出版本號，改取自用戶端資料。用戶端資料已含之後版本的角色，那些角色不在任何頁面上。公告未寫日期的下半角色只給版本，不給日期。',
			'名稱有五種寫法：英文 (Katya)、繁體中文 (卡嘉)、簡體中文 (卡嘉)、日文 (カーチャ)、韓文 (카지아)。頁面網址使用小寫英文名稱。公告可能以引號寫出與用戶端不同的名稱（"Ada" 即伊薇）。',
			'技能、溯源與武器效果的說明，是各頁寫明之提交中用戶端的遊戲文字，語言與頁面相同。',
			'武器在版本公告的「New Weapons」一節列出後才列入；1.0 上線時的武器，以及沒有公告提到的棘刺絕響，取自用戶端資料。公告與資料的版本不同時，武器頁會寫明。',
			'本站不屬於潘神工作室，也不屬於英雄遊戲；以官方公告為準。',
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
		summary: '《二重螺旋》（Duet Night Abyss）的非官方资料站：可操作角色与其技能、溯源，武器与其熔炼效果，以及各版本，读自官方公告与游戏本身的文字。',
		heading: '回答之前',
		notes: [
			'《二重螺旋》没有角色与武器卡池：依各版本公告，角色可经其密函（委托密函）免费获得或在商店购买，武器可经铸造免费获得或在商店购买。',
			'版本更新以维护开始，维护时间以 UTC+8 写成，所有服务器同时停机。公告中标「服务器时间」的时刻依各服务器自己的时钟计算。页面只给日期，不说现在开放什么。',
			'角色在官方公告或游戏上线显示其已推出后才列入。推出版本取自公告；1.0 与 1.1 版没有留存的公告写出版本号，改取自客户端数据。客户端数据已含之后版本的角色，那些角色不在任何页面上。公告未写日期的下半角色只给版本，不给日期。',
			'名称有五种写法：英文 (Katya)、繁体中文 (卡嘉)、简体中文 (卡嘉)、日文 (カーチャ)、韩文 (카지아)。页面网址使用小写英文名称。公告可能以引号写出与客户端不同的名称（"Ada" 即伊薇）。',
			'技能、溯源与武器效果的说明，是各页写明之提交中客户端的游戏文字，语言与页面相同。',
			'武器在版本公告的“New Weapons”一节列出后才列入；1.0 上线时的武器，以及没有公告提到的棘刺绝响，取自客户端数据。公告与数据的版本不同时，武器页会写明。',
			'本站不属于潘神工作室，也不属于英雄游戏；以官方公告为准。',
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
		summary: '『デュエットナイトアビス』（Duet Night Abyss）の非公式資料サイト：操作キャラクターとそのスキル・オリジン、武器とその製錬効果、各バージョンを、公式のお知らせとゲーム本体のテキストから読み取ってまとめている。',
		heading: '回答の前に',
		notes: [
			'『デュエットナイトアビス』にはキャラクターと武器のガチャがない。各バージョンのお知らせのとおり、キャラクターは密書（依頼密書）で無料入手またはショップで購入、武器は製造で無料入手またはショップで購入する。',
			'バージョンアップはメンテナンスから始まり、その時間は UTC+8 で書かれ、全サーバーが同時に停止する。お知らせで「サーバー時間」とある時刻は各サーバーの時計で数える。ページは日付だけを載せ、いま何が開催中かは書かない。',
			'キャラクターは、公式のお知らせかリリースによって実装が示されてから載せる。実装バージョンはお知らせによるが、番号を書いたお知らせが残っていない 1.0 と 1.1 はクライアントデータによる。クライアントデータには後のバージョンのキャラクターも入っているが、それはどのページにも載せない。日付を書かないお知らせの後半キャラクターは、バージョンだけを載せる。',
			'名前は5通りある：英語 (Katya)、繁体字 (卡嘉)、簡体字 (卡嘉)、日本語 (カーチャ)、韓国語 (카지아)。ページのアドレスは小文字の英語名である。お知らせが引用符付きでクライアントと異なる名前を書くことがある（"Ada" はイブ）。',
			'スキル・オリジン・武器効果の説明は、各ページが示すコミットのクライアントにあるゲームのテキストで、ページと同じ言語のものである。',
			'武器は、バージョンのお知らせの「New Weapons」の節に載ってから載せる。リリース時（1.0）の武器と、どのお知らせにも出てこない荊棘のレクイエムはクライアントデータによる。お知らせとデータでバージョンが違う武器は、その武器のページに書いてある。',
			'このサイトは Pan Studio にも Hero Games にも属さない。公式のお知らせが優先する。',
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
		summary: '《듀엣 나이트 어비스》(Duet Night Abyss)의 비공식 자료 사이트: 플레이어블 캐릭터와 스킬·근원, 무기와 용해 효과, 각 버전을 공식 공지와 게임 자체의 텍스트에서 읽어 정리했다.',
		heading: '답하기 전에',
		notes: [
			'《듀엣 나이트 어비스》에는 캐릭터와 무기 뽑기가 없다. 각 버전 공지대로 캐릭터는 편지(의뢰 편지)로 무료로 얻거나 상점에서 사고, 무기는 주조로 무료로 얻거나 상점에서 산다.',
			'버전 업데이트는 점검으로 시작하며 점검 시간은 UTC+8로 적혀 있고 모든 서버가 동시에 멈춘다. 공지에서 「서버 시간」으로 표시된 시각은 각 서버의 시계로 계산한다. 페이지는 날짜만 싣고 지금 무엇이 열려 있는지는 쓰지 않는다.',
			'캐릭터는 공식 공지나 게임 출시로 출시가 확인된 뒤에 싣는다. 출시 버전은 공지에서 가져오며, 번호를 적은 공지가 남아 있지 않은 1.0과 1.1은 클라이언트 데이터에서 가져온다. 클라이언트 데이터에는 이후 버전의 캐릭터도 들어 있지만 어느 페이지에도 없다. 날짜를 밝히지 않은 공지의 후반 캐릭터는 버전만 싣는다.',
			'이름은 다섯 가지로 쓴다: 영어(Katya), 중국어 번체(卡嘉), 중국어 간체(卡嘉), 일본어(カーチャ), 한국어(카지아). 페이지 주소는 소문자 영어 이름이다. 공지가 따옴표로 클라이언트와 다른 이름을 쓸 때가 있다("Ada"는 이브).',
			'스킬·근원·무기 효과 설명은 각 페이지가 밝힌 커밋의 클라이언트에 있는 게임 텍스트이며 페이지와 같은 언어다.',
			'무기는 버전 공지의 「New Weapons」 항목에 실린 뒤에 싣는다. 출시(1.0) 때의 무기와 어느 공지에도 나오지 않는 가시 돋친 절규는 클라이언트 데이터에서 가져온다. 공지와 데이터의 버전이 다르면 무기 페이지에 적는다.',
			'이 사이트는 Pan Studio에도 Hero Games에도 속하지 않는다. 공식 공지가 우선한다.',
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
