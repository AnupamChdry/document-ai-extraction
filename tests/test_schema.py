import pytest
from pydantic import ValidationError

from doc_extraction.schema import Receipt


def test_valid_receipt_parses():
    r = Receipt.model_validate(
        {
            "items": [{"name": "Nasi Goreng", "quantity": 2, "price": 40000}],
            "total": 40000,
        }
    )
    assert r.items[0].name == "Nasi Goreng"
    assert r.total == 40000


def test_negative_total_raises_validation_error():
    with pytest.raises(ValidationError):
        Receipt.model_validate({"items": [], "total": -5})


def test_empty_receipt_is_valid():
    r = Receipt()
    assert r.items == []


def test_json_schema_contains_items():
    # Week 2: this schema goes into the VLM prompt
    schema = Receipt.model_json_schema()
    assert "items" in schema["properties"]
