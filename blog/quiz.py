"""Clojure quiz questions (Japanese)."""

CLOJURE_QUIZ = [
    {
        "id": 1,
        "question": "Clojure が主に動作するプラットフォームはどれ？",
        "choices": ["JVM", ".NET CLR のみ", "ブラウザのネイティブエンジンのみ", "Python インタプリタ"],
        "answer": 0,
        "explanation": "Clojure は JVM 上で動作する Lisp 方言です（ClojureScript は JS 向け）。",
    },
    {
        "id": 2,
        "question": "関数を定義する主なマクロはどれ？",
        "choices": ["defun", "defn", "fn-def", "function"],
        "answer": 1,
        "explanation": "`defn` で名前付き関数を定義します。匿名関数は `fn` や `#(...)` です。",
    },
    {
        "id": 3,
        "question": "`[1 2 3]` のリテラルが表すコレクションは？",
        "choices": ["リスト (list)", "ベクトル (vector)", "セット (set)", "マップ (map)"],
        "answer": 1,
        "explanation": "`[]` はベクトル、`()` はリスト、`#{}` はセット、`{}` はマップです。",
    },
    {
        "id": 4,
        "question": "Clojure のデフォルトのデータの性質として正しいものは？",
        "choices": [
            "可変（mutable）が基本",
            "不変（immutable）が基本",
            "すべて遅延評価のみ",
            "すべて静的型付き",
        ],
        "answer": 1,
        "explanation": "コアのデータ構造は不変です。状態変更には atom / ref / agent などを使います。",
    },
    {
        "id": 5,
        "question": "`(map inc [1 2 3])` を実現したときの結果は？",
        "choices": ["(2 3 4)", "[2 3 4]", "#{2 3 4}", "{1 2, 2 3, 3 4}"],
        "answer": 0,
        "explanation": "`map` は遅延シーケンスを返すため、実現するとリスト `(2 3 4)` になります。",
    },
    {
        "id": 6,
        "question": "キーワード `:name` について正しい説明は？",
        "choices": [
            "変数の別名",
            "自分自身を評価する識別子で、マップのキーによく使う",
            "文字列の短縮形で変更不可",
            "マクロ専用の予約語",
        ],
        "answer": 1,
        "explanation": "キーワードは自分自身に評価され、マップのキーやオプション指定によく使われます。",
    },
    {
        "id": 7,
        "question": "共有可能な可変状態を扱うのに適した参照型は？",
        "choices": ["var のみ", "atom", "string", "vector"],
        "answer": 1,
        "explanation": "`atom` は独立した状態の同期的な更新に使います。`swap!` / `reset!` で更新します。",
    },
    {
        "id": 8,
        "question": "`(if true \"yes\" \"no\")` の評価結果は？",
        "choices": ["true", "\"yes\"", "\"no\"", "nil"],
        "answer": 1,
        "explanation": "`if` は条件が真なら then 節を評価します。Clojure では `nil` と `false` 以外が真です。",
    },
    {
        "id": 9,
        "question": "名前空間を切り替える（または作成する）フォームは？",
        "choices": ["(package ...)", "(ns ...)", "(module ...)", "(import-ns ...)"],
        "answer": 1,
        "explanation": "`ns` マクロで名前空間を宣言・切り替えます。",
    },
    {
        "id": 10,
        "question": "Clojure の設計思想として特に強調されるものは？",
        "choices": [
            "オブジェクト指向の継承を最優先する",
            "シンプルさと不変データ、関数型プログラミング",
            "コンパイル時の厳密な静的型のみを強制する",
            "グローバル可変状態を推奨する",
        ],
        "answer": 1,
        "explanation": "Clojure はシンプルさ、不変データ、関数型、ホスト相互運用を重視します。",
    },
]
