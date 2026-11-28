# Claudeエコシステム 調査ロングリスト（2026-11-28時点）

## 読み方
- **【確認】**：今回、公式ページ等を実際に読んで確認した。
- **【要確認】**：実在はするが、今回は公式ページを読んでいない（私の知識ベース）。導入前に公式で確認してください。
- 費用：**Pro内**＝今のPro契約（月$20、年払い$17/月）で使える。**別料金**＝API従量課金や別契約。
- Proの使用量は、claude.ai・Claude Code・Desktopで共通の枠です（5時間ごと＋週ごとの上限）。【確認】
- 注意：ChatGPT側の依頼文は開発・マーケ寄りです。下村さんの目標（小学校の先生、学業優先）に直接効くのは「★」をつけました。

---

## 第1部：全候補一覧

### ① Anthropic公式の製品・機能

| 名称 | 概要 | 連携・利用方法 | 費用 | 環境 | 確認 |
|---|---|---|---|---|---|
| Claude Chat（Projects） | 資料を置いて、継続的に相談できる作業場。★ | claude.ai | Pro内 | Web/Desktop/アプリ | 【確認】https://claude.com/pricing/pro |
| Artifacts | チャットから、Webページやツールを作って公開する。 | チャット内 | Pro内 | Web/Desktop | 【要確認】 |
| Research | 複数の情報源を調べてレポートにする。 | チャットで有効化 | Pro内 | Web/Desktop | 【確認】Pro表に記載 |
| Memory | 会話をまたいで好みを覚える。 | 設定 | Pro内 | 各種 | 【確認】Pro表に記載 |
| Skills | 手順書をClaudeに覚えさせる。繰り返す作業に向く。★ | 設定／Code | Pro内 | 各種 | 【確認】Pro表に記載 |
| Connectors | Gmail・カレンダー等とつなぐ。★ | 設定 | Pro内 | 各種 | 【確認】 |
| Desktop Extensions（.mcpb） | ローカルのMCPサーバーをダブルクリックで入れる。 | 設定 > Desktop app > Extensions | Pro内 | Desktop | 【確認】ディレクトリへの新規提出は終了、直接インストールは可 |
| Claude Code | PCのファイルとコマンドをClaudeが操作して開発する。 | ターミナル／VS Code／Desktop／Web | Pro内（使用量は共通枠） | 下表参照 | 【確認】 |
| Cowork | 目標を渡すと、フォルダやツールをまたいで作業する。定期実行もできる。★ | Desktopアプリ | Pro内（Chatより使用量が早く減る） | Desktop。**Windows対応は今回未確認**（取得したページはmacOSのみ表示） | 【確認】https://claude.com/product/cowork |
| Claude in Chrome | ログイン済みのブラウザで、クリック・入力・フォーム入力をする。 | Chrome拡張 | 有料プラン全て（Pro内） | Chrome | 【確認】https://claude.com/chrome 一般提供 |
| Computer Use | 画面を見て、マウス・キーボードを操作する。 | Desktop／API | Desktopは許可制、APIは従量課金 | Desktop/API | 【確認】APIドキュメント |
| Sheets・Whiteboards（beta） | 表計算とホワイトボードの作成。★ | チャット | Pro内 | Web | 【確認】Pro表に記載 |
| Claude for Microsoft 365／Outlook | Office系ファイル・メールとの連携。 | 拡張／コネクタ | Pro内 | 各種 | 【確認】Pro表に記載 |

### ② Claude Marketplace【確認】https://claude.com/blog/claude-marketplace
- 2026-09-23公開。3つの区分：コネクタとプラグイン／エージェントと製品／サービスパートナー。
- 件数は記事と一覧ページで食い違い（「2,000以上」と「1,228」）。
- 確認できたコネクタ：Google Drive、Gmail、Google Calendar、Canva、Notion、Microsoft 365、Figma、Slack、Atlassian、HubSpot、Asana、Linear、monday.com、Supabase、Shopify、Box、Granola。
- 確認できたプラグイン：Frontend Design、Superpowers、Code Review、Context7、Code Simplifier、Playwright。
- エージェント・製品（CrowdStrike、Cursor、Harvey、Legora、Lovable、Snowflake）は、企業の契約済み利用枠で買う仕組み。**個人のProで買えるかは未確認**。
- 注意：Claude Code用の「プラグインのマーケットプレイス」とは別物です。【確認】

### ③ MCP・Connectors
| 名称 | 概要 | 費用 | 確認 |
|---|---|---|---|
| MCP公式リファレンスサーバー | Everything、Fetch、Filesystem、Git、Memory、Sequential Thinking、Time | 無料 | 【確認】https://github.com/modelcontextprotocol/servers |
| MCP Registry | 公開済みMCPサーバーの登録簿 | 無料 | 【確認】https://registry.modelcontextprotocol.io/ |
| アーカイブ済みサーバー | GitHub、GitLab、Google Drive、Slack、Sentry、Postgres等は旧版。**現行扱いしない**。Brave Searchは公式版に移行、SlackはZencoder版 | — | 【確認】 |
| カスタムコネクタ（リモートMCP） | 自分で作ったMCPサーバーをつなぐ | 無料（サーバー費用は別） | 【確認】https://support.claude.com/en/articles/10949351 |
| Claude Code用MCP | `/mcp` で状態確認。ツール検索が標準で有効 | 無料 | 【確認】https://code.claude.com/docs/en/mcp.md |

### ④ Claude Code 拡張機能【確認】https://code.claude.com/docs/en/features-overview
| 名称 | 何ができるか |
|---|---|
| CLAUDE.md | 毎回読み込まれる規則。200行以下が目安。`/doctor` で整理案が出る |
| Rules（`.claude/rules/`） | 特定のファイルを開いた時だけ読む規則 |
| Skills | 手順書。`/名前` で呼ぶか、Claudeが必要時に使う。標準で `/code-review`、`/batch`、`/debug` |
| Subagents | 別の作業領域で動く助手。要約だけ返す |
| Dynamic workflows | Claudeが書いたスクリプトで、多数のサブエージェントを裏で動かし、結果を1つにまとめる |
| Hooks | イベント（ツール実行後、起動時など）でコマンド等を自動実行 |
| Plugins | Skills・agents・hooks・MCP・LSP・出力スタイルを1つにまとめた配布物 |
| Marketplaces | プラグインの目録。`/plugin marketplace add owner/repo` |
| LSP（コード理解）プラグイン | pyright-lsp、typescript-lsp、gopls-lsp、rust-analyzer-lsp、clangd-lsp、csharp-lsp、jdtls-lsp、kotlin-lsp、php-lsp、ruby-lsp、swift-lsp、lua-lsp、liquid-lsp。別途、言語サーバー本体が必要 |
| 開発ワークフロー系プラグイン | commit-commands、code-review、feature-dev |
| 出力スタイル | 返答の口調・形式を切り替える |
| Artifacts | セッションの成果を、非公開のWebページとして公開 |
| Cross-session messaging | 自分の別セッションにメッセージを渡す |
| 非対話モード `claude -p` | スクリプトや自動化から呼ぶ（インストール済みプラグインは使える） |
| Agent SDK | 上記を自作アプリに組み込む（Python／TypeScript） |
| 対応環境 | ターミナル、Desktopアプリ（Codeタブ）、VS Code、JetBrains、クラウド実行（Web） |
- 公式マーケットは `claude-plugins-official` と `claude-community`。旧 `claude-code-plugins` は非推奨。【確認】
- 今回の調査で、Git Worktrees、GitHub Actions／GitLab CI、Slack連携、Agent Teamsの説明ページは**読めていません**【要確認】。

### ⑤ 外部開発ツール（Claudeと組み合わせる）
| 名称 | 連携の形 | 確認 |
|---|---|---|
| Context7 | プラグイン（最新のライブラリ資料を参照） | 【確認】Marketplace掲載 |
| Playwright | プラグイン（ブラウザ自動操作・テスト）。Claude Codeに標準のPlaywright環境も別にある | 【確認】Marketplace掲載 |
| Figma | コネクタ（デザインを読む） | 【確認】 |
| Supabase | コネクタ（DB・認証） | 【確認】 |
| Linear／Atlassian（Jira） | コネクタ | 【確認】 |
| Shopify | コネクタ | 【確認】 |
| Frontend Design／Superpowers／Code Simplifier | プラグイン | 【確認】名前のみ。中身は未確認 |
| GitHub | 公式GitHub MCPサーバーあり。Marketplaceの一覧では今回確認できず | 【要確認】 |
| VS Code／JetBrains | Claude Code拡張・連携 | 【確認】 |
| Docker、Vercel、Netlify、Firebase、Sentry、Postman | MCPサーバーの有無は各社で異なる | 【要確認】 |

### ⑥ 業務・生産性
| 名称 | 連携の形 | 確認 |
|---|---|---|
| Google Workspace（Drive／Gmail／Calendar） | コネクタ | 【確認】★ |
| Microsoft 365／Outlook | コネクタ／拡張 | 【確認】 |
| Slack、Notion、Asana、monday.com、HubSpot、Box | コネクタ | 【確認】 |
| Granola（会議メモ） | コネクタ | 【確認】名前のみ |
| Canva | コネクタ | 【確認】 |
| Dropbox、Airtable、Trello、ClickUp、Zoom | 連携の有無・形態 | 【要確認】 |

### ⑦ マーケティング・データ分析
- ほぼ全て【要確認】です。Marketplaceで確認できたのは HubSpot、Shopify、Canva だけです。
- GA4、Search Console、Google Ads、Meta Ads、BigQuery、Looker Studio、Tableau、Power BI：公式／ベンダー提供のMCPや連携があるかは**今回未調査**。ない場合は、CSVを渡して分析、またはAPI経由になります。
- Claude Codeに「Data」機能（Pro内）。【確認】Pro表に記載（詳細未確認）。

### ⑧ クリエイティブ
- Canva、Figma：コネクタ【確認】。
- Adobe、動画・画像・音声生成AI：Claudeから直接操作できるかは**今回未調査**【要確認】。Claude自体は画像・音声を生成しません（私の知識ベース）。
- スライド：ClaudeのSlides作成、Google Slidesコネクタ（下村さんの環境で接続済み）。

### ⑨ 自動化・エージェント
| 名称 | 概要 | 確認 |
|---|---|---|
| Coworkの定期タスク | 無人で定期実行 | 【確認】 |
| Claude Codeのhooks／`-p`／workflows | 自動化の部品 | 【確認】 |
| Claude in Chrome | ブラウザ作業の自動化 | 【確認】 |
| n8n、Zapier、Make、Power Automate、Dify、Flowise | 外部の自動化基盤。MCPやAPIでClaudeとつなぐ | 【要確認】 |

### ⑩ API・開発者向け【確認】https://platform.claude.com/docs/en/home
- 現行モデル：Opus 5.5、Sonnet 5.5、Haiku 5.5、Fable 5.2。
- Messages API、Tool use（Web検索・Web取得・コード実行・ツール検索は、Anthropic側で動くツール）、Computer use、MCP connector、Batch API、Prompt caching、Structured outputs。
- Batch APIは標準料金の50%。キャッシュ割引と併用可。【確認】
- **API利用はProとは別課金**です（Console側）。【確認】
- Agent SDK：Python／TypeScript。公式文書は、claude.aiのログインやProの上限を、第三者の製品が提供することを認めていません。APIキーを使います。【確認】
- `total_cost_usd` は推定値で、請求額ではありません。【確認】

### ⑪ その他
- Claude Code用の自作プラグイン配布：`claude plugin validate` で検証、`create-marketplace` で目録を作れる。【確認】
- OSSのMCPサーバー・コミュニティ製プラグインは大量にあります。**信頼できるものかは1件ずつ確認が必要**です。プラグインはコードを実行できます。【確認】

---

## 第2部：注目すべき組み合わせ
1. **Gmail＋カレンダー＋Skills**：メール・予定を読み、締切をまとめる朝の要約。
2. **Cowork＋Drive＋定期タスク**：資料フォルダを定期的に整理・要約。
3. **Claude Code＋Playwright＋Context7**：サイト修正を、最新の資料に合わせて書き、ブラウザで動作確認。
4. **Claude Code＋Subagents＋Hooks**：作業中に自動でテスト・書式検査。
5. **Claude Code＋CLAUDE.md＋Skills**：判断基準を、毎回読ませて蓄積。
6. **Figma＋Claude Code**：デザインから画面を実装。
7. **Claude in Chrome＋Sheets**：Web上の情報を表に集める。
8. **MCP＋n8n＋Slack**：他の仕組みから呼び出す通知・集計【要確認】。
9. **BigQuery＋GA4＋Claude**：分析の質問を自然文で【要確認】。
10. **Agent SDK＋Batch API**：大量文書の一括処理を安く【確認】。

---

## 第3部：発掘アイデア（32件）

**仕事・学業の手作業を減らす**
1. 授業資料のPDFを、要点＋小テストに変換（Project＋Skills）★
2. シラバスのスクショから締切を抽出し、カレンダーに登録（Calendarコネクタ）★
3. 週次の予定・課題の棚卸しを、毎週決まった時刻に自動作成（Cowork定期タスク）★
4. レポートの提出前チェック用Skill（字数・必須事項・出典）★
5. 指導案のひな形Skill（学習指導要領の観点で穴を指摘）★
6. 模擬授業のつまずき予想を、子ども役のClaudeに出させる★
7. 教職教養の間違い問題を溜めて、再出題する★
8. 期限切れタスクの自動棚卸しと、完了確認の質問★

**サービスをまたいで処理**
9. Gmailの受信を「要返信／情報／不要」に分類（返信は人が確認）
10. 予定が重なりそうな日に、前日に警告
11. Driveの資料から、ミーティング前の要約を作る
12. スクショ→カレンダー登録→リマインダー
13. Notion／Slackの議論を、決定事項だけに圧縮【要確認】
14. HubSpotの顧客メモを、次回提案の下書きに【確認：コネクタあり】

**自分専用の業務システム化**
15. 判断ログを、1か月後にClaudeが採点
16. 自分の文体を、直された箇所からSkillに反映
17. 「反対意見係」Skill（決める前に反論）
18. 古い情報を月1で質問して更新
19. CLAUDE.mdに、秘密情報を読まない規則を入れる
20. Hooksで、危険なコマンドの前に確認を出す

**AI同士の役割分担**
21. 書く係と、減点を探す係を分ける（Subagents）
22. 調査係と整理係に分けて、並列で調べる（workflows）
23. 事実確認だけを別担当にして、出典を検証

**定期収集・分析**
24. 教員採用の要項の変更を、毎年決まった時期に確認
25. 興味のある分野の新着を、毎週まとめる
26. 競合・市場調査を定期レポート化（Research）
27. GA4の週次サマリー【要確認】

**ローカルとクラウドの連携**
28. PCのVaultを、Claude Codeで整理（フォルダのバックアップが前提）
29. Desktop Extensionでローカルファイルを読む
30. クラウドセッションとPCセッションの引き継ぎ

**自作ツール**
31. 自作MCPで、自分専用の単語帳・予定表にアクセス
32. 自作プラグインに、Skills・規則をまとめて他PCにも配る

---

## 第4部：導入判断の整理
| 候補 | 難易度 | 手間（初期／維持） | 追加料金 | 効果 | 必要な知識 | セキュリティ注意 |
|---|---|---|---|---|---|---|
| Projects／Skills／Memory | 低 | 小／小 | なし | 大 | なし | 個人情報を入れすぎない |
| Gmail／Calendar／Driveコネクタ | 低 | 小／小 | なし | 大 | なし | メール内の指示に従わせない（プロンプトインジェクション）。送信は必ず確認 |
| Research | 低 | なし | なし（使用量大） | 中 | なし | 出典の確認 |
| Cowork | 中 | 中／小 | なし（使用量が早く減る） | 大 | フォルダの扱い | 削除は承認制。対象フォルダを絞る。Windows対応を確認 |
| Claude in Chrome | 中 | 小／小 | なし | 中 | なし | 銀行・健康・認証情報のサイトでは使わない。防御は完全ではない |
| Claude Code基本 | 中 | 中／小 | なし（使用量共通） | 大 | ターミナル初級 | 起動場所で設定が変わる（ルートから起動） |
| Hooks／CLAUDE.md | 中 | 中／中 | なし | 大 | JSON・スクリプト初級 | ガードの穴を試験で確認 |
| プラグイン導入 | 中 | 小／小 | なし | 中 | なし | **プラグインは任意のコードを実行できる**。入れる前に中身を読む |
| Subagents／workflows | 高 | 中／中 | 使用量が増える | 中 | 設計の考え方 | 範囲を狭く |
| 自作MCP／Desktop Extension | 高 | 大／中 | なし | 中 | プログラミング | 外部から読む情報の扱い |
| n8n／Zapier／Make | 中〜高 | 中／中 | 別料金あり【要確認】 | 中 | 設定 | 認証情報の保管 |
| Agent SDK／API | 高 | 大／中 | **API従量課金（Proとは別）** | 状況次第 | Python／TypeScript | APIキーの管理 |
| マーケティング系（GA4等） | 中〜高 | 中／中 | 要確認 | 用途次第 | 各ツール | 会社のデータは許可の範囲で |

## 未確認のまま残した点
- Coworkが**Windowsで使えるか**。
- Marketplaceの「エージェントと製品」を個人のProで買えるか。
- GitHub MCPの現行の公式提供形態。
- マーケティング系・クリエイティブ系の公式MCP有無。
- Git Worktrees、Agent Teams、GitHub Actions、Slack連携のClaude Code側ページ。
- n8n・Zapier・Make・Dify・Flowise・Docker等の、現行の公式URL。

## 主な出典
- https://claude.com/blog/claude-marketplace
- https://claude.com/pricing/pro
- https://claude.com/product/cowork
- https://claude.com/chrome
- https://code.claude.com/docs/en/features-overview
- https://code.claude.com/docs/en/discover-plugins
- https://code.claude.com/docs/en/plugins-reference
- https://code.claude.com/docs/en/plugins/anthropic-marketplaces.md
- https://code.claude.com/docs/en/agent-sdk/overview
- https://platform.claude.com/docs/en/home
- https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview
- https://github.com/modelcontextprotocol/servers
- https://support.claude.com/en/articles/10949351
