// Compiled but not run: the types must accept and refuse the right things.
import { validateReferences, withDefaults, type LidDefinition, type PlateDefinition, type WellOpeningShape } from "../src/index.js";

const plate: PlateDefinition = withDefaults("plate", { name: "x", well_opening_shape: "hexagonal" });
const known: WellOpeningShape = "circular";
const height: number | null = plate.height_mm;
const lid: LidDefinition = withDefaults("lid", { name: "example_lid", lid_type: "loose", vented: false });
const innerDepth: number | null = lid.inner_depth_mm;
const gripOffset: number | null = lid.default_grip_offset_mm;
const referenceLid: string = plate.reference_lid_name;
const compatibleLids: string[] = plate.compatible_lid_names;
validateReferences("plate", plate);
validateReferences("tube_rack", { reference_tube_name: "tube", compatible_tube_names: ["tube"] });
validateReferences("pipette_tip_box", { reference_tip_name: "tip", compatible_tip_names: ["tip"] });

// @ts-expect-error a reference is a single catalog name
validateReferences("tube_rack", { reference_tube_name: ["tube"] });
// @ts-expect-error venting must be a boolean or null
withDefaults("lid", { name: "x", vented: "no" });
// @ts-expect-error the reference is a single catalog name
withDefaults("tube_rack", { name: "rack", reference_lid_name: ["example_lid"] });
// @ts-expect-error a grip height is a number or null
withDefaults("lid", { name: "x", default_grip_offset_mm: "3.5" });
// @ts-expect-error a number is not text
withDefaults("plate", { name: "x", height_mm: "tall" });
// @ts-expect-error a name is required
withDefaults("plate", { height_mm: 1 });

export { compatibleLids, gripOffset, height, innerDepth, known, referenceLid };
