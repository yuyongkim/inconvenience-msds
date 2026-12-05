"""Parsing rules of the ingredient summariser, each taken from a real label
pattern in the Paper 4 Open Beauty Facts corpus."""

from pipeline.ingredient_summary import parse_list, plan_summary, summarize


def names(text):
    return [i.name for i in parse_list(text)]


def flags(text):
    return [i.labelled_allergen for i in parse_list(text) if i.labelled_allergen]


def test_slash_stays_inside_one_name():
    assert names("Water, Caprylic/Capric Triglyceride, Glycerin") == [
        "Water", "Caprylic/Capric Triglyceride", "Glycerin"]


def test_other_separators_split():
    assert names("Aqua · Glycerin • Parfum ; Linalool") == ["Aqua", "Glycerin", "Parfum", "Linalool"]
    assert names("AQUA - GLYCERIN - LIMONENE") == ["AQUA", "GLYCERIN", "LIMONENE"]


def test_unspaced_hyphen_and_decimal_stay():
    assert names("PEG-40 Hydrogenated Castor Oil, C.I. 77891") == [
        "PEG-40 Hydrogenated Castor Oil", "C.I. 77891"]


def test_spaced_dash_after_alpha_is_a_prefix():
    assert flags("Parfum, Alpha - Isomethyl Ionone") == ["alpha-isomethyl ionone"]


def test_full_stop_before_a_name_splits():
    assert names("Parfum, Limonene. Linalool.") == ["Parfum", "Limonene", "Linalool"]


def test_footnote_marks_are_dropped():
    assert names("Aloe Leaf Juice*, Linalool**, *Limonene") == ["Aloe Leaf Juice", "Linalool", "Limonene"]
    assert flags("Linalool* *Natural component of essential oils") == ["linalool"]


def test_lookup_ignores_notes_numbers_and_hyphens():
    assert flags("Citronellol (T296275/1), Limonene (5989-27-5), Coumarin 0.004%") == [
        "citronellol", "limonene", "coumarin"]
    assert flags("Methyl-2-Octynoate, D-Limonene") == ["methyl 2-octynoate", "limonene"]
    assert flags("Evernia Prunastri (Oakmoss) Extract") == ["evernia prunastri"]


def test_korean_allergen_name():
    assert flags("정제수, 리날룰, 헥실신남알") == ["linalool", "hexyl cinnamal"]


def test_long_list_drops_nothing_silently():
    items = parse_list(", ".join(f"Ingredient {n}" for n in range(60)))
    plan = plan_summary(items)
    read = len(plan.head) + len(plan.flagged) + len(plan.rest)
    assert len(plan.head) == 4
    assert read + plan.remaining == 60
    assert "나머지 48가지는 생략했습니다." in summarize(", ".join(f"Ingredient {n}" for n in range(60)))


def test_allergens_inside_split_brackets():
    assert flags("Parfum (Hexyl Cinnamal, Citronellol)") == ["hexyl cinnamal", "citronellol"]
    assert flags("COUMARIN (PI02111]") == ["coumarin"]
    assert flags("Parfum (Fragrance)") == []
