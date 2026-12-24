// Compiled but not run: the types must accept and refuse the right things.
import { withDefaults, type LidDefinition, type PlateDefinition, type WellOpeningShape } from "../src/index.js";

const plate: PlateDefinition = withDefaults("plate", { name: "x", well_opening_shape: "hexagonal" });
const known: WellOpeningShape = "circular";
const height: number | null = plate.height_mm;
const lid: LidDefinition = withDefaults("lid", { name: "example_lid", lid_type: "loose", vented: false });
const innerDepth: number | null = lid.inner_depth_mm;

// @ts-expect-error venting must be a boolean or null
withDefaults("lid", { name: "x", vented: "no" });
// @ts-expect-error a number is not text
withDefaults("plate", { name: "x", height_mm: "tall" });
// @ts-expect-error a name is required
withDefaults("plate", { height_mm: 1 });

export { height, innerDepth, known };
