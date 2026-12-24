// Compiled but not run: the types must accept and refuse the right things.
import { withDefaults, type PlateDefinition, type WellOpeningShape } from "../src/index.js";

const plate: PlateDefinition = withDefaults("plate", { name: "x", well_opening_shape: "hexagonal" });
const known: WellOpeningShape = "circular";
const height: number | null = plate.height_mm;

// @ts-expect-error a number is not text
withDefaults("plate", { name: "x", height_mm: "tall" });
// @ts-expect-error a name is required
withDefaults("plate", { height_mm: 1 });

export { height, known };
