from app.analysis.tfidf import GROUPS, custom_tokenizer, make_vectorizer, analyze_group


def test_canonical_tokenizer_preserves_complexity_and_numbers():
    tokens = custom_tokenizer("O(n^2) brute force db2 db1")
    assert "o(n^2)" in tokens
    assert "brute" in tokens
    assert "db2" in tokens
    assert "db1" in tokens


def test_vectorizer_uses_canonical_configuration():
    vectorizer = make_vectorizer()
    config = vectorizer.get_params()

    assert config["token_pattern"] is None
    assert config["lowercase"] is False
    assert config["ngram_range"] == (1, 2)
    assert config["use_idf"] is True
    assert config["smooth_idf"] is True
    assert config["sublinear_tf"] is False
    assert config["norm"] == "l2"
    assert config["min_df"] == 1


def test_six_groups_are_only_a1a2_cross_question_groups():
    assert GROUPS == (
        ("A1", "Q1"), ("A1", "Q2"), ("A1", "Q3"),
        ("A2", "Q1"), ("A2", "Q2"), ("A2", "Q3"),
    )


def test_group_pairs_are_unique_without_self_pairs_and_sorted():
    result = analyze_group(["o(n)", "o(n)", "brute force"], ["001", "002", "003"])

    assert result["documents"] == 3
    assert result["statistics"]["count"] == 3
    assert all("001" != pair["nim_right"] for pair in result["pairs"])
    pair_scores = [pair["similarity"] for pair in result["pairs"]]
    assert pair_scores == sorted(pair_scores, reverse=True)
    assert len({pair["pair_id"] for pair in result["pairs"]}) == 3


def test_empty_group_does_not_create_pairs():
    result = analyze_group(["o(n)"], ["001"])

    assert result["documents"] == 1
    assert result["pairs"] == []
    assert result["statistics"]["count"] == 0
