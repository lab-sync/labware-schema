//! Every record in `fixtures/` must behave the same here as in the other languages.

use lab_sync_labware::*;
use serde::{de::DeserializeOwned, Serialize};
use serde_json::{json, Map, Value};

fn read(path: &str) -> Vec<Value> {
    serde_json::from_str(&std::fs::read_to_string(path).unwrap()).unwrap()
}

fn complete(slug: &str, record: &Value) -> Value {
    let mut out = Map::from_iter([("description".to_owned(), json!(""))]);
    for f in labware_type(slug).unwrap().fields {
        let default = match f.default {
            DefaultValue::Text(t) => json!(t),
            DefaultValue::Bool(b) => json!(b),
            DefaultValue::EmptyList => json!([]),
            _ => Value::Null,
        };
        out.insert(f.key.to_owned(), default);
    }
    out.extend(record.as_object().unwrap().clone());
    Value::Object(out)
}

/// Numbers compare by value, so that 9 equals 9.0.
fn same(a: &Value, b: &Value) -> bool {
    match (a, b) {
        (Value::Number(x), Value::Number(y)) => x.as_f64() == y.as_f64(),
        (Value::Array(x), Value::Array(y)) => x.len() == y.len() && x.iter().zip(y).all(|(p, q)| same(p, q)),
        (Value::Object(x), Value::Object(y)) => {
            x.len() == y.len() && x.iter().all(|(k, v)| y.get(k).is_some_and(|w| same(v, w)))
        }
        _ => a == b,
    }
}

fn convert<T: DeserializeOwned + Serialize>(record: &Value) -> serde_json::Result<Value> {
    serde_json::to_value(serde_json::from_value::<T>(record.clone())?)
}

fn through_struct(slug: &str, record: &Value) -> serde_json::Result<Value> {
    match slug {
        "plate" => convert::<PlateDefinition>(record),
        "lid" => convert::<LidDefinition>(record),
        "tube" => convert::<TubeDefinition>(record),
        "tube_rack" => convert::<TubeRackDefinition>(record),
        "pipette_tip" => convert::<PipetteTipDefinition>(record),
        "pipette_tip_box" => convert::<PipetteTipBoxDefinition>(record),
        other => panic!("unknown type {other}"),
    }
}

fn round_trip(path: &str) {
    for case in read(path) {
        let (slug, record) = (case["type"].as_str().unwrap(), &case["record"]);
        let written = through_struct(slug, record).unwrap_or_else(|e| panic!("{}: {e}", record["name"]));
        let expected = complete(slug, record);
        assert!(same(&expected, &written), "{expected}\n{written}");
    }
}

#[test]
fn valid_records_round_trip() {
    round_trip("../../fixtures/valid.json");
}

/// More valid records, such as a whole catalog, in the format of `valid.json`.
#[test]
fn extra_records_round_trip() {
    if let Ok(path) = std::env::var("LABWARE_RECORDS") {
        round_trip(&path);
    }
}

#[test]
fn invalid_records_are_refused() {
    for case in read("../../fixtures/invalid.json") {
        let result = through_struct(case["type"].as_str().unwrap(), &case["record"]);
        assert!(result.is_err(), "{}", case["reason"]);
    }
}

#[test]
fn new_matches_reading_only_a_name() {
    let read: PlateDefinition = serde_json::from_value(json!({"name": "x"})).unwrap();
    assert_eq!(read, PlateDefinition::new("x"));
    let read: PipetteTipDefinition = serde_json::from_value(json!({"name": "x"})).unwrap();
    assert_eq!(read, PipetteTipDefinition::new("x"));
}

#[test]
fn standalone_lid() {
    let lid: LidDefinition = serde_json::from_value(json!({
        "name": "example_lid", "vented": false, "default_grip_offset_mm": 3.5
    })).unwrap();
    for alias in ["plate_lid", "tube-rack-lid", "pipette-tip-box-lid"] {
        assert_eq!(labware_type(alias).unwrap().slug, "lid");
    }
    assert_eq!(lid.vented, Some(false));
    assert_eq!(lid.inner_depth_mm, None);
    assert_eq!(lid.default_grip_offset_mm, Some(3.5));
}

#[test]
fn rack_catalog_names() {
    let mut rack: TubeRackDefinition = serde_json::from_value(json!({
        "name": "rack", "reference_tube_name": "tube", "compatible_tube_names": ["tube"],
        "compatible_lid_names": ["low_lid", "high_lid"], "reference_lid_name": "high_lid"
    })).unwrap();
    assert_eq!(rack.reference_tube_name, rack.compatible_tube_names[0]);
    assert_eq!(rack.reference_lid_name, rack.compatible_lid_names[1]);

    rack.reference_tube_name = "Tube".to_owned();
    assert!(rack.validate_references().unwrap_err().contains("reference_tube_name"));
    rack.reference_tube_name.clear();
    assert!(rack.validate_references().is_ok());
    rack.compatible_lid_names.clear();
    assert!(rack.validate_references().unwrap_err().contains("reference_lid_name"));
}

#[test]
fn missing_compatible_tips_report_both_fields() {
    let err = serde_json::from_str::<PipetteTipBoxDefinition>(
        r#"{"name":"box","reference_tip_name":"tip"}"#,
    ).unwrap_err();
    assert!(err.to_string().contains("reference_tip_name"));
    assert!(err.to_string().contains("compatible_tip_names"));
}

#[test]
fn every_type_has_an_embedded_schema() {
    for t in LABWARE_TYPES {
        let filename = format!("{}.schema.json", t.slug);
        assert!(SCHEMAS.iter().any(|(name, _)| *name == filename), "{filename}");
    }
}
