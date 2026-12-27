/**
 * Dimensioned drawings of labware records, to scale.
 *
 * `drawLabware("plate", record, "cross-section")` returns one SVG document. A drawing shows what the record says:
 * every dimension line carries the field's label and the record's own value, in a group marked `data-field`.
 *
 * Where the record leaves out a size the drawing needs, a typical one stands in. Its dimension is then drawn in the
 * note color, with the size it is drawn at and a question mark, in a group that is also marked `data-assumed`. A
 * note under the drawing says what the mark means and names the stood-in fields that have no dimension in the view,
 * and all of them are listed in `data-assumed` on the `<svg>` element. An optional feature the record says nothing
 * about (a corner notch, a chimney, a perimeter wall, a flange projection, a lid) is left out without a note. Walls
 * that have no field of their own are drawn 1 mm thick.
 *
 * `drawing.py` in the Python package is this file line for line, and both give the same text for the same
 * record. Change them together: the drawings in `fixtures/drawings` are compared with both.
 */

/** The views of each labware type. The first is the one to show when there is room for one. */
export const DRAWING_VIEWS: Readonly<Record<string, readonly string[]>> = {
  plate: ["top", "front", "side", "cross-section", "well-cross-section", "stacked"],
  lid: ["top", "cross-section"],
  tube: ["cross-section"],
  tube_rack: ["top", "cross-section"],
  pipette_tip: ["cross-section"],
  pipette_tip_box: ["top", "cross-section"],
};

/** Colors by role. Pass one of these names as `theme`, or a mapping that replaces some colors of the light one. */
export const THEMES: Readonly<Record<string, Readonly<Record<string, string>>>> = {
  light: {
    background: "#ffffff",
    ink: "#1f2937",
    body: "#e5e7eb",
    flange: "#cbd5e1",
    shade: "#9ca3af",
    cavity: "#ffffff",
    lid: "#bfdbfe",
    accent: "#fde68a",
    dim: "#1d4ed8",
    ext: "#93c5fd",
    grey: "#6b7280",
    note: "#b45309",
  },
  dark: {
    background: "#111827",
    ink: "#e5e7eb",
    body: "#374151",
    flange: "#4b5563",
    shade: "#6b7280",
    cavity: "#111827",
    lid: "#1e3a8a",
    accent: "#92400e",
    dim: "#93c5fd",
    ext: "#1e40af",
    grey: "#9ca3af",
    note: "#fbbf24",
  },
};

// LABELS is at the end of the file

/** How each known bottom shape is drawn in section. Any other shape is drawn flat. */
const BOTTOMS: Readonly<Record<string, string>> = {
  flat: "flat",
  conical: "conical",
  pcr: "conical",
  v: "conical",
  pyramid: "conical",
  patterned: "patterned",
  spheroid: "spheroid",
  round: "spheroid",
  u: "spheroid",
  c: "filleted_flat",
};

const PCR_TIP = 0.15; // the radius of the dome at the tip of a PCR well, as a share of the width of its cone
const SIZE = 12.0; // font size, px
const CHAR = 0.56; // width of an average character, as a share of the font size
const LINE = 15.0; // line height of a wrapped label
const SMALL = 26.0; // a dimension shorter than this gets its arrows on the outside
const TAIL = 14.0; // length of an outside arrow's tail
const LANE = 18.0; // between two vertical dimension lines side by side
const WALL = 1.0; // mm, a wall with no field of its own
const NOTCH = 4.0; // mm, the leg of a corner notch seen from above
const SPAN = 440.0; // px, the longest side of an item
const TALL = 420.0; // px, the most height an item is given
const HIGH = 1000.0; // px, the most height a panel is given with its dimensions
const NARROW = 640.0; // px, the least width of a sheet, so that text is the same size in most drawings
const WIDE = 800.0; // px, panels that would make a sheet wider than this go on a new row
const LISTED = 6; // the most assumed fields a sheet names in its note
const CONTROL = /[\x00-\x08\x0b\x0c\x0e-\x1f]/g;

/** A number with at most two decimals, the same in every language: halves round away from zero. */
function n(x: number): string {
  const k = Math.floor(Math.abs(x) * 100 + 0.5);
  const whole = Math.floor(k / 100);
  const frac = k % 100;
  let text = String(whole);
  if (frac !== 0) {
    text += "." + (frac % 10 === 0 ? String(Math.floor(frac / 10)) : (frac < 10 ? "0" : "") + String(frac));
  }
  return x < 0 && k > 0 ? "-" + text : text;
}

/** The square root of `x`, by Heron's rule: sums and quotients only, so every language gives the same digits. */
function root(x: number): number {
  if (x <= 0) {
    return 0.0;
  }
  let r = x > 1 ? x : 1.0;
  let i = 0;
  while (i < 40) {
    r = (r + x / r) / 2;
    i += 1;
  }
  return r;
}

/** A share of 1 with four decimals. */
function n4(x: number): string {
  const k = Math.floor(x * 10000 + 0.5);
  return k >= 10000 ? "1" : "0." + ("000" + String(k)).slice(-4);
}

function esc(text: string): string {
  const out = text.replace(CONTROL, "");
  return out.replaceAll("&", "&amp;").replaceAll("<", "&lt;").replaceAll(">", "&gt;").replaceAll('"', "&quot;");
}

/** The width a label is given when placing it. */
function tw(text: string): number {
  return text.length * SIZE * CHAR;
}

/** A number a drawing can use. One that is not finite, or beyond 100 m either way, counts as missing. */
function number(v: unknown): number | null {
  if (typeof v !== "number") {
    return null;
  }
  if (!(-100000 <= v && v <= 100000)) {
    // also true of a NaN
    return null;
  }
  return v;
}

/** A record, and the fields a typical value stood in for. */
class Rec {
  slug: string;
  record: Readonly<Record<string, unknown>>;
  assume: Readonly<Record<string, unknown>>;
  assumed: Record<string, boolean>;
  /** The assumed fields that a dimension shows, with a question mark. */
  marked: Record<string, boolean>;

  constructor(slug: string, record: Readonly<Record<string, unknown>>, assume: Readonly<Record<string, unknown>>) {
    this.slug = slug;
    this.record = record;
    this.assume = assume;
    this.assumed = {};
    this.marked = {};
  }

  /** The value, or `null` when the record has none. 0 counts as a value. */
  opt(key: string): number | null {
    const v = number(this.record[key]);
    return v !== null && v >= 0 ? v : null;
  }

  has(key: string): boolean {
    return this.opt(key) !== null;
  }

  /** Whether a typical value stood in for `key`. */
  stood(key: string): boolean {
    return Object.hasOwn(this.assumed, key);
  }

  /** Note that `key` is missing and give the value drawn in its place. */
  standIn(key: string, fallback: number): number {
    this.assumed[key] = true;
    const v = number(this.assume[key]);
    return v !== null && v >= 0 ? v : fallback;
  }

  /** A size, which has to be more than 0. */
  num(key: string, fallback: number): number {
    let v = this.opt(key);
    if (v !== null && v > 0) {
      return v;
    }
    v = this.standIn(key, fallback);
    return v > 0 ? v : fallback;
  }

  /** A size that may be 0. */
  num0(key: string, fallback: number): number {
    const v = this.opt(key);
    return v !== null ? v : this.standIn(key, fallback);
  }

  count(key: string, fallback: number, most: number): number {
    const v = this.opt(key);
    if (v !== null && v >= 1) {
      return Math.min(most, Math.floor(v));
    }
    this.assumed[key] = true;
    return fallback;
  }

  /** A categorical value in lower case, or an empty string. */
  word(key: string): string {
    const v = this.record[key];
    return typeof v === "string" ? v.replace(/^[ \t\r\n]+|[ \t\r\n]+$/g, "").toLowerCase() : "";
  }

  kind(key: string, fallback: string): string {
    const v = this.word(key);
    if (v !== "") {
      return v;
    }
    this.assumed[key] = true;
    return fallback;
  }

  flag(key: string): boolean {
    return this.record[key] === true;
  }

  label(key: string): string {
    const labels = LABELS[this.slug]!;
    return Object.hasOwn(labels, key) ? labels[key]! : key;
  }

  value(key: string): string {
    const v = this.opt(key);
    const text = n(v !== null ? v : 0.0);
    return key.endsWith("_um") ? text + " µm" : text;
  }
}

type Point = [number, number];
/** A step of an outline: `[0, x, y]` is a line to a point, `[1, x, y, rx, ry, sweep]` an arc to it. */
type Seg = number[];

/** A dimension that waits for its place: key, from, to and the two ends its extension lines start from. */
type VDim = [string, number, number, number, number];
/** The same for a horizontal one, with the side its text prefers. */
type HDim = [string, number, number, number, number, string];

/** The same outline walked from its end back to `start`. */
function reversed(start: Point, segs: Seg[]): Seg[] {
  const points: Point[] = [start];
  for (const g of segs) {
    points.push([g[1]!, g[2]!]);
  }
  const out: Seg[] = [];
  let i = segs.length - 1;
  while (i >= 0) {
    const g = segs[i]!;
    const p = points[i]!;
    if (g[0] === 1) {
      out.push([1, p[0], p[1], g[3]!, g[4]!, 1 - g[5]!]);
    } else {
      out.push([0, p[0], p[1]]);
    }
    i -= 1;
  }
  return out;
}

function path(start: Point, segs: Seg[], closed: boolean): string {
  let d = "M" + n(start[0]) + " " + n(start[1]);
  for (const g of segs) {
    if (g[0] === 1) {
      d += " A" + n(g[3]!) + " " + n(g[4]!) + " 0 0 " + n(g[5]!) + " " + n(g[1]!) + " " + n(g[2]!);
    } else {
      d += " L" + n(g[1]!) + " " + n(g[2]!);
    }
  }
  return closed ? d + "Z" : d;
}

function points(start: Point, segs: Seg[]): Point[] {
  const out: Point[] = [start];
  for (const g of segs) {
    out.push([g[1]!, g[2]!]);
  }
  return out;
}

/** A label on lines of about 14 characters, with the value after it. */
function wrap(label: string, value: string): string[] {
  const lines = [""];
  for (const word of label.split(" ")) {
    if (lines[lines.length - 1] !== "" && lines[lines.length - 1]!.length + word.length > 13) {
      lines.push("");
    }
    lines[lines.length - 1] = (lines[lines.length - 1]! + " " + word).trim();
  }
  if (value !== "") {
    if (lines[lines.length - 1]!.length + value.length <= 15) {
      lines[lines.length - 1] = lines[lines.length - 1]! + " " + value;
    } else {
      lines.push(value);
    }
  }
  return lines;
}

/** One panel of a drawing. Coordinates are pixels, Y down. Dimensions find their own place around the shapes. */
class Canvas {
  rec: Rec;
  pal: Readonly<Record<string, string>>;
  /** Each the element without its style, then the style. */
  shapes: string[][];
  exts: string[];
  texts: string[];
  dims: string[];
  x0: number;
  y0: number;
  x1: number;
  y1: number;
  top: HDim[];
  bottom: HDim[];
  left: VDim[];
  right: VDim[];
  caption: string;
  /** Pixels per mm. A view sets it, so that a dimension can say the size a stood-in field is drawn at. */
  scale: number;

  constructor(rec: Rec, pal: Readonly<Record<string, string>>) {
    this.rec = rec;
    this.pal = pal;
    this.scale = 0.0;
    this.shapes = [];
    this.exts = [];
    this.texts = [];
    this.dims = [];
    this.x0 = Infinity;
    this.y0 = Infinity;
    this.x1 = -Infinity;
    this.y1 = -Infinity;
    this.top = [];
    this.bottom = [];
    this.left = [];
    this.right = [];
    this.caption = "";
  }

  grow(x: number, y: number): void {
    this.x0 = Math.min(this.x0, x);
    this.y0 = Math.min(this.y0, y);
    this.x1 = Math.max(this.x1, x);
    this.y1 = Math.max(this.y1, y);
  }

  _style(fill: string, width: number, dash: boolean, field: string): string {
    let out = ' fill="' + (fill === "none" ? "none" : this.pal[fill]!) + '" stroke="' + this.pal["ink"]! + '"';
    out += ' stroke-width="' + n(width) + '" stroke-linejoin="round"';
    if (dash) {
      out += ' stroke-dasharray="5 3"';
    }
    if (field !== "") {
      out += ' data-field="' + field + '"';
    }
    return out;
  }

  /** An outline, filled unless `fill` is `none`. */
  path(start: Point, segs: Seg[], fill: string = "body", width: number = 1.2, dash: boolean = false,
       closed: boolean = true, field: string = ""): void {
    for (const p of points(start, segs)) {
      this.grow(p[0], p[1]);
    }
    this.shapes.push(['<path d="' + path(start, segs, closed) + '"', this._style(fill, width, dash, field)]);
  }

  poly(pts: Point[], fill: string = "body", width: number = 1.2, dash: boolean = false, closed: boolean = true,
       field: string = ""): void {
    const segs: Seg[] = [];
    for (const p of pts.slice(1)) {
      segs.push([0, p[0], p[1]]);
    }
    this.path(pts[0]!, segs, fill, width, dash, closed, field);
  }

  rect(x: number, y: number, w: number, h: number, fill: string = "body", width: number = 1.2,
       dash: boolean = false): void {
    this.poly([[x, y], [x + w, y], [x + w, y + h], [x, y + h]], fill, width, dash);
  }

  /** A rectangle with rounded corners. */
  rrect(x: number, y: number, w: number, h: number, r: number, fill: string = "body", width: number = 1.2,
        dash: boolean = false): void {
    r = Math.max(0.0, Math.min(r, w / 2, h / 2));
    if (r < 0.5) {
      this.rect(x, y, w, h, fill, width, dash);
      return;
    }
    this.grow(x, y);
    this.grow(x + w, y + h);
    this.shapes.push(
      [
        '<rect x="' + n(x) + '" y="' + n(y) + '" width="' + n(w) + '" height="' + n(h) + '" rx="' + n(r) + '"',
        this._style(fill, width, dash, ""),
      ]
    );
  }

  circle(x: number, y: number, r: number, fill: string = "cavity", width: number = 1.0): void {
    this.grow(x - r, y - r);
    this.grow(x + r, y + r);
    this.shapes.push(
      ['<circle cx="' + n(x) + '" cy="' + n(y) + '" r="' + n(r) + '"', this._style(fill, width, false, "")]
    );
  }

  /** A thin line: the element without its style, then the style. */
  _stroke(x1: number, y1: number, x2: number, y2: number, color: string, dash: string): string[] {
    this.grow(x1, y1);
    this.grow(x2, y2);
    return [
      '<path d="M' + n(x1) + " " + n(y1) + " L" + n(x2) + " " + n(y2) + '"',
      ' stroke="' + this.pal[color]! + '" stroke-width="1" fill="none"'
      + (dash !== "" ? ' stroke-dasharray="' + dash + '"' : ""),
    ];
  }

  _line(x1: number, y1: number, x2: number, y2: number, color: string, dash: string): string {
    const parts = this._stroke(x1, y1, x2, y2, color, dash);
    return parts[0]! + parts[1]! + "/>";
  }

  /** A thin line. */
  line(x1: number, y1: number, x2: number, y2: number, color: string = "grey", dash: string = ""): void {
    this.shapes.push(this._stroke(x1, y1, x2, y2, color, dash));
  }

  /** The surface an item stands on. */
  plane(y: number, x1: number, x2: number, text: string = "Resting plane"): void {
    this.line(x1, y, x2, y, "grey", "10 4 2 4");
    if (text !== "") {
      this.text(x2, y + 14, text, "end", "grey");
    }
  }

  _text(x: number, y: number, text: string, anchor: string, color: string, bold: boolean): string {
    const w = tw(text);
    const left = anchor === "start" ? x : (anchor === "end" ? x - w : x - w / 2);
    this.grow(left, y - SIZE * 0.85);
    this.grow(left + w, y + SIZE * 0.25);
    const weight = bold ? ' font-weight="600"' : "";
    return (
      '<text x="' + n(x) + '" y="' + n(y) + '" text-anchor="' + anchor + '" fill="' + this.pal[color]! + '"'
      + weight + ' stroke="' + this.pal["background"]! + '" stroke-width="3" stroke-linejoin="round"'
      + ' paint-order="stroke">' + esc(text) + "</text>"
    );
  }

  /** Text with its baseline at `y`. */
  text(x: number, y: number, text: string, anchor: string = "middle", color: string = "ink",
       bold: boolean = false): void {
    this.texts.push(this._text(x, y, text, anchor, color, bold));
  }

  /** An arrow head at a point, pointing in the direction given. */
  _arrow(x: number, y: number, dx: number, dy: number, color: string): string {
    const a = 8;
    const b = 3;
    const points = (
      n(x) + "," + n(y) + " " + n(x - dx * a + dy * b) + "," + n(y - dy * a + dx * b) + " "
      + n(x - dx * a - dy * b) + "," + n(y - dy * a - dx * b)
    );
    return '<polygon points="' + points + '" fill="' + this.pal[color]! + '"/>';
  }

  // Dimensions. `h` and `v` wait for a free lane outside the shapes; `hAt` and `vAt` go where they are told.

  /** Whether a dimension of `key` shows a typical value: one stood in for it, and the scale is known. */
  _typical(key: string): boolean {
    return this.scale > 0 && this.rec.stood(key);
  }

  /** Whether `key` gets a dimension: the record has it, or the drawing can say what stood in for it. */
  _shown(key: string): boolean {
    return this._typical(key) || this.rec.has(key);
  }

  /** What a dimension `span` px long says after its label: the record's value, or the size drawn and a `?`. */
  _value(key: string, span: number): string {
    if (!this._typical(key)) {
      return this.rec.value(key);
    }
    const um = key.endsWith("_um");
    return n(span / this.scale * (um ? 1000 : 1)) + (um ? " µm" : "") + "?";
  }

  /** The start of a dimension's group. One that shows a typical value is marked, and counted as shown. */
  _group(key: string): string {
    if (!this._typical(key)) {
      return '<g data-field="' + key + '">';
    }
    this.rec.marked[key] = true;
    return '<g data-field="' + key + '" data-assumed="true">';
  }

  /** A horizontal dimension above or below the shapes, with extension lines from `ext1` and `ext2`. */
  h(key: string, x1: number, x2: number, ext1: number, ext2: number, side: string = "top",
    prefer: string = "right"): void {
    if (this._shown(key) && x2 > x1) {
      (side === "top" ? this.top : this.bottom).push([key, x1, x2, ext1, ext2, prefer]);
    }
  }

  /** A vertical dimension left or right of the shapes, from `y1` (upper) to `y2` (lower). */
  v(key: string, y1: number, y2: number, ext1: number, ext2: number, side: string = "right"): void {
    if (this._shown(key) && y2 > y1) {
      (side === "left" ? this.left : this.right).push([key, y1, y2, ext1, ext2]);
    }
  }

  hAt(key: string, x1: number, x2: number, y: number, prefer: string = "right"): void {
    if (this._shown(key) && x2 > x1) {
      this._h(key, x1, x2, y, null, null, prefer);
    }
  }

  vAt(key: string, y1: number, y2: number, x: number, side: string = "right"): void {
    if (this._shown(key) && y2 > y1) {
      this._v(key, y1, y2, x, null, null, side, side === "right" ? x + 7 : x - 7, (y1 + y2) / 2);
    }
  }

  /**
   * A field that is not a distance between two lines, pointed at with a leader.
   *
   * With `value` the note gives the field's value, which is `span` px in the drawing.
   */
  note(key: string, x: number, y: number, tx: number, ty: number, anchor: string, value: boolean = false,
       span: number = 0.0): void {
    const color = value && this._typical(key) ? "note" : "dim";
    const text = this.rec.label(key) + (value ? " " + this._value(key, span) : "");
    let out = (color === "note" ? this._group(key) : '<g data-field="' + key + '">');
    out += this._line(x, y, tx, ty, color, "");
    out += '<circle cx="' + n(x) + '" cy="' + n(y) + '" r="2.5" fill="' + this.pal[color]! + '"/>';
    out += this._text(tx + (anchor === "start" ? 4 : -4), ty + 4, text, anchor, color, false);
    this.dims.push(out + "</g>");
  }

  _hText(key: string, x1: number, x2: number): string {
    return this.rec.label(key) + " " + this._value(key, x2 - x1);
  }

  /** The room a horizontal dimension takes along X: from, to, and whether its text sits between the arrows. */
  _hSpan(key: string, x1: number, x2: number, prefer: string): [number, number, number] {
    const w = tw(this._hText(key, x1, x2));
    const small = x2 - x1 < SMALL;
    if (!small && w + 10 <= x2 - x1) {
      return [x1 - 4, x2 + 4, 1];
    }
    const a = x1 - (small ? TAIL : 0);
    const b = x2 + (small ? TAIL : 0);
    if (prefer === "left") {
      return [a - 10 - w, b + 4, 0];
    }
    return [a - 4, b + 10 + w, 0];
  }

  _h(key: string, x1: number, x2: number, y: number, ext1: number | null, ext2: number | null,
     prefer: string): void {
    const text = this._hText(key, x1, x2);
    const span = this._hSpan(key, x1, x2, prefer);
    const small = x2 - x1 < SMALL;
    // A typical value is drawn in the note color, its extension lines dotted.
    const typical = this._typical(key);
    const color = typical ? "note" : "dim";
    const faint = typical ? "note" : "ext";
    const dots = typical ? "1 3" : "";
    if (ext1 !== null && ext2 !== null) {
      let ext = this._group(key);
      const ends: Point[] = [[x1, ext1], [x2, ext2]];
      for (const [x, e] of ends) {
        ext += this._line(x, e + (y > e ? 3 : -3), x, y + (y > e ? 4 : -4), faint, dots);
      }
      this.exts.push(ext + "</g>");
    }
    const a = x1 - (small ? TAIL : 0);
    const b = x2 + (small ? TAIL : 0);
    let out = this._group(key) + this._line(a, y, b, y, color, "");
    out += this._arrow(x1, y, small ? 1 : -1, 0, color) + this._arrow(x2, y, small ? -1 : 1, 0, color);
    if (span[2] === 1) {
      out += this._text((x1 + x2) / 2, y - 5, text, "middle", color, false);
    } else if (prefer === "left") {
      out += this._text(a - 6, y + 4, text, "end", color, false);
    } else {
      out += this._text(b + 6, y + 4, text, "start", color, false);
    }
    this.dims.push(out + "</g>");
  }

  _vLines(key: string, y1: number, y2: number): string[] {
    return wrap(this.rec.label(key), this._value(key, y2 - y1));
  }

  /** A vertical dimension at `x` whose label starts at `tx` and is centered on `ty`. */
  _v(key: string, y1: number, y2: number, x: number, ext1: number | null, ext2: number | null, side: string,
     tx: number, ty: number): void {
    const lines = this._vLines(key, y1, y2);
    const small = y2 - y1 < SMALL;
    const typical = this._typical(key);
    const color = typical ? "note" : "dim";
    const faint = typical ? "note" : "ext";
    const dots = typical ? "1 3" : "";
    if (ext1 !== null && ext2 !== null) {
      let ext = this._group(key);
      const ends: Point[] = [[y1, ext1], [y2, ext2]];
      for (const [y, e] of ends) {
        ext += this._line(e + (x > e ? 3 : -3), y, x + (x > e ? 4 : -4), y, faint, dots);
      }
      this.exts.push(ext + "</g>");
    }
    const a = y1 - (small ? TAIL : 0);
    const b = y2 + (small ? TAIL : 0);
    let out = this._group(key) + this._line(x, a, x, b, color, "");
    out += this._arrow(x, y1, 0, small ? 1 : -1, color) + this._arrow(x, y2, 0, small ? -1 : 1, color);
    const at = Math.min(Math.max(ty, y1), y2);
    if (Math.abs(tx - x) > 8 || at !== ty) {
      // The label is not beside its line: a leader joins them.
      out += this._line(x, at, side === "right" ? tx - 3 : tx + 3, ty, color, "2 2");
    }
    const anchor = side === "right" ? "start" : "end";
    for (let i = 0; i < lines.length; i++) {
      const text = lines[i]!;
      out += this._text(tx, ty + 4 + (i - (lines.length - 1) / 2) * LINE, text, anchor, color, false);
    }
    this.dims.push(out + "</g>");
  }

  /**
   * Give every waiting dimension its place.
   *
   * Vertical ones stand close together in lanes, with their labels in one column beyond the last lane. A
   * horizontal one takes the nearest lane to the shapes that has room for it and its label.
   */
  finish(): void {
    const gx0 = this.x0;
    const gy0 = this.y0;
    const gx1 = this.x1;
    const gy1 = this.y1;
    // the room each vertical dimension's label takes: left, top, right, bottom
    const blocks: [number, number, number, number][] = [];
    for (const side of ["left", "right"]) {
      const waiting = shortestFirst(side === "left" ? this.left : this.right, gy0, gy1, gx0, gx1);
      const lanes: [number, number][][] = [];
      const lane: number[] = [];
      const order: number[] = [];
      let i = 0;
      while (i < waiting.length) {
        const d = waiting[i]!;
        const tail = d[2] - d[1] < SMALL ? TAIL : 0.0;
        let k = 0;
        while (!laneFree(lanes, k, d[1] - tail, d[2] + tail)) {
          k += 1;
        }
        lanes[k]!.push([d[1] - tail, d[2] + tail]);
        lane.push(k);
        let j = order.length;
        while (j > 0 && waiting[order[j - 1]!]![1] + waiting[order[j - 1]!]![2] > d[1] + d[2]) {
          j -= 1;
        }
        order.splice(j, 0, i);
        i += 1;
      }
      const wanted: number[] = [];
      const heights: number[] = [];
      for (const i of order) {
        wanted.push((waiting[i]![1] + waiting[i]![2]) / 2);
        heights.push(this._vLines(waiting[i]![0], waiting[i]![1], waiting[i]![2]).length * LINE);
      }
      const centers = spread(wanted, heights);
      const sign = side === "right" ? 1.0 : -1.0;
      const edge = side === "right" ? gx1 : gx0;
      const tx = edge + sign * (16 + (lanes.length - 1) * LANE + 7);
      for (let n = 0; n < order.length; n++) {
        const i = order[n]!;
        const d = waiting[i]!;
        let width = 0.0;
        for (const text of this._vLines(d[0], d[1], d[2])) {
          width = Math.max(width, tw(text));
        }
        blocks.push([Math.min(tx, tx + sign * width), centers[n]! - heights[n]! / 2, Math.max(tx, tx + sign * width),
                     centers[n]! + heights[n]! / 2]);
        this._v(d[0], d[1], d[2], edge + sign * (16 + lane[i]! * LANE), d[3], d[4], side, tx, centers[n]!);
      }
    }
    for (const side of ["top", "bottom"]) {
      const lanes: [number, number][][] = [];
      for (const d of shortestFirst(side === "top" ? this.top : this.bottom, gx0, gx1, gy0, gy1)) {
        const span = this._hSpan(d[0], d[1], d[2], d[5]);
        let k = 0;
        let y = 0.0;
        while (true) {
          y = side === "top" ? gy0 - 16 - k * 26 : gy1 + 26 + k * 26;
          let clear = laneFree(lanes, k, span[0], span[1]);
          for (const block of blocks) {
            if (
              span[0] < block[2] + 6
              && block[0] - 6 < span[1]
              && y - 18 < block[3]
              && block[1] < y + 10
            ) {
              clear = false;
            }
          }
          if (clear || k > 12) {
            break;
          }
          k += 1;
        }
        lanes[k]!.push([span[0], span[1]]);
        this._h(d[0], d[1], d[2], y, d[3], d[4], d[5]);
      }
    }
  }
}

/** Whether lane `i` has nothing between `lo` and `hi`. A lane that was never used is added. */
function laneFree(lanes: [number, number][][], i: number, lo: number, hi: number): boolean {
  while (lanes.length <= i) {
    lanes.push([]);
  }
  for (const taken of lanes[i]!) {
    if (lo < taken[1] + 6 && taken[0] - 6 < hi) {
      return false;
    }
  }
  return true;
}

/**
 * Dimensions in the order they take their lanes: a short one goes nearer the shapes than a long one.
 *
 * One that ends well outside the shapes, between `lo` and `hi`, is left out: the record gives a position that
 * is not on the item. Extension lines start no further out than the shapes reach.
 */
function shortestFirst<D extends VDim | HDim>(dims: D[], lo: number, hi: number, extLo: number, extHi: number): D[] {
  const out: D[] = [];
  for (const d of dims) {
    if (d[1] < lo - 60 || d[2] > hi + 60) {
      continue;
    }
    d[3] = Math.min(Math.max(d[3], extLo), extHi);
    d[4] = Math.min(Math.max(d[4], extLo), extHi);
    let j = out.length;
    while (j > 0 && out[j - 1]![2] - out[j - 1]![1] > d[2] - d[1]) {
      j -= 1;
    }
    out.splice(j, 0, d);
  }
  return out;
}

/**
 * Where to center each label of a column: as near as can be to where it is wanted, without touching the next.
 *
 * `wanted` is in order from the top. Labels that would touch are moved together, as a group around its middle.
 */
function spread(wanted: number[], heights: number[]): number[] {
  const gap = 5.0;
  // first label, how many, height, sum of the tops its labels ask the group to have
  const groups: [number, number, number, number][] = [];
  let i = 0;
  while (i < wanted.length) {
    let cur: [number, number, number, number] = [i, 1.0, heights[i]!, wanted[i]! - heights[i]! / 2];
    while (groups.length > 0) {
      const prev = groups[groups.length - 1]!;
      if (prev[3] / prev[1] + prev[2] + gap <= cur[3] / cur[1]) {
        break;
      }
      groups.pop();
      cur = [prev[0], prev[1] + cur[1], prev[2] + gap + cur[2], prev[3] + cur[3] - cur[1] * (prev[2] + gap)];
    }
    groups.push(cur);
    i += 1;
  }
  const out: number[] = [];
  for (const group of groups) {
    let y = group[3] / group[1];
    let k = 0;
    while (k < group[1]) {
      const h = heights[Math.floor(group[0]) + k]!;
      out.push(y + h / 2);
      y += h + gap;
      k += 1;
    }
  }
  return out;
}

/** The shapes as elements. Neighbours with the same style share it in a group, which keeps a big grid small. */
function grouped(shapes: string[][]): string[] {
  const out: string[] = [];
  let i = 0;
  while (i < shapes.length) {
    let j = i + 1;
    while (j < shapes.length && shapes[j]![1]! === shapes[i]![1]!) {
      j += 1;
    }
    if (j - i < 3) {
      out.push(shapes[i]![0]! + shapes[i]![1]! + "/>");
      i += 1;
      continue;
    }
    out.push("<g" + shapes[i]![1]! + ">");
    while (i < j) {
      out.push(shapes[i]![0]! + "/>");
      i += 1;
    }
    out.push("</g>");
  }
  return out;
}

/** The finished file: the panels in rows, then what was cut and what was assumed. */
function sheet(rec: Rec, pal: Readonly<Record<string, string>>, view: string, title: string, panels: Canvas[],
               caption: string): string {
  const gap = 40.0;
  const pad = 14.0;
  const rows: Canvas[][] = [[]];
  const widths: number[] = [0.0];
  const shrink: number[] = [];
  for (const c of panels) {
    c.finish();
    // A record whose sizes make no sense together can ask for a huge panel. It is drawn smaller.
    if (c.x1 < c.x0) {
      c.grow(0, 0);
    }
    const k = Math.min(1.0, 1.5 * WIDE / Math.max(1.0, c.x1 - c.x0), HIGH / Math.max(1.0, c.y1 - c.y0));
    shrink.push(k);
    const w = (c.x1 - c.x0) * k;
    if (rows[rows.length - 1]!.length > 0 && widths[rows.length - 1]! + gap + w > WIDE) {
      rows.push([]);
      widths.push(0.0);
    }
    widths[rows.length - 1]! += w + (rows[rows.length - 1]!.length > 0 ? gap : 0.0);
    rows[rows.length - 1]!.push(c);
  }
  let full = NARROW;
  for (const w of widths) {
    full = Math.max(full, w);
  }
  const body: string[] = [];
  let y = pad;
  let nth = 0;
  let i = 0;
  while (i < rows.length) {
    let half = 0.0;
    let under = 0.0;
    let j = 0;
    while (j < rows[i]!.length) {
      const c = rows[i]![j]!;
      half = Math.max(half, (c.y1 - c.y0) / 2 * shrink[nth + j]!);
      if (c.caption !== "") {
        under = 24.0;
      }
      j += 1;
    }
    let x = pad + (full - widths[i]!) / 2;
    for (const c of rows[i]!) {
      const k = shrink[nth]!;
      const move = "translate(" + n(x - c.x0 * k) + " " + n(y + half - (c.y0 + c.y1) / 2 * k) + ")";
      body.push('<g transform="' + move + (k < 1 ? " scale(" + n4(k) + ")" : "") + '">');
      for (const shape of grouped(c.shapes)) {
        body.push(shape);
      }
      for (const ext of c.exts) {
        body.push(ext);
      }
      for (const text of c.texts) {
        body.push(text);
      }
      for (const dim of c.dims) {
        body.push(dim);
      }
      if (c.caption !== "") {
        body.push(c._text((c.x0 + c.x1) / 2, c.y1 + 18, c.caption, "middle", "grey", false));
      }
      body.push("</g>");
      x += (c.x1 - c.x0) * k + gap;
      nth += 1;
    }
    y += 2 * half + under + (i < rows.length - 1 ? gap / 2 : 0.0);
    i += 1;
  }
  const notes = [(caption !== "" ? caption + " " : "") + "Dimensions in mm."];
  const keys = Object.keys(rec.assumed).sort();
  if (keys.length > 0) {
    // The fields a dimension shows explain themselves with their mark. The others are named.
    const names: string[] = [];
    let more = 0;
    for (const key of keys) {
      if (rec.marked[key] === true) {
        continue;
      }
      if (names.length < LISTED) {
        names.push(rec.label(key));
      } else {
        more += 1;
      }
    }
    const listed = names.join(", ") + (more > 0 ? " and " + String(more) + " more." : ".");
    if (names.length === keys.length - more) {
      notes.push("Not published, drawn with typical values: " + listed);
    } else {
      notes.push(
        "? marks a size that is not published and is drawn with a typical value."
        + (names.length > 0 ? " Also not published: " + listed : "")
      );
    }
  }
  const room = Math.floor(full / (SIZE * CHAR));
  const lines: [string, string][] = [];
  for (nth = 0; nth < notes.length; nth++) {
    const note = notes[nth]!;
    let line = "";
    for (const word of note.split(" ")) {
      if (line !== "" && line.length + word.length + 1 > room) {
        lines.push([line, nth === 1 ? "note" : "grey"]);
        line = "";
      }
      line = (line + " " + word).trim();
    }
    lines.push([line, nth === 1 ? "note" : "grey"]);
  }
  y += 12;
  const height = y + lines.length * LINE + pad;
  const out = [
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ' + n(full + 2 * pad) + " " + n(height)
    + '" width="' + n(full + 2 * pad) + '" height="' + n(height)
    + '" font-family="Helvetica, Arial, sans-serif" font-size="' + n(SIZE) + '" role="img" data-labware="'
    + rec.slug + '" data-view="' + view + '" data-assumed="' + keys.join(" ") + '">',
    "<title>" + esc(title) + "</title>",
    '<rect width="' + n(full + 2 * pad) + '" height="' + n(height) + '" fill="' + pal["background"]! + '"/>',
  ];
  for (const item of body) {
    out.push(item);
  }
  y += SIZE;
  for (const item of lines) {
    out.push(
      '<text x="' + n(pad) + '" y="' + n(y) + '" fill="' + pal[item[1]]! + '">' + esc(item[0]) + "</text>"
    );
    y += LINE;
  }
  out.push("</svg>");
  out.push("");
  return out.join("\n");
}

// Shapes shared by several drawings.

/** Inward chevrons touch the two walls at the height a gripper takes hold. */
function grip(c: Canvas, left: number, right: number, y: number): void {
  const sides: [number, number][] = [[left, -1], [right, 1]];
  for (const [tip, outward] of sides) {
    const tail = tip + 12 * outward;
    c.poly(
      [[tail, y - 11], [tip, y], [tail, y + 11], [tail, y + 7], [tip + 4 * outward, y], [tail, y - 7]], "shade"
    );
    c.line(tip + 26 * outward, y, tail, y, "grey", "8 3 2 3");
  }
}

/** A rectangle seen from above with some corners cut, clockwise from the back left. */
function chamfered(x0: number, y0: number, x1: number, y1: number, leg: number, nw: boolean, ne: boolean, se: boolean,
                   sw: boolean): Point[] {
  const pts: Point[] = [];
  if (nw) {
    pts.push([x0, y0 + leg]);
    pts.push([x0 + leg, y0]);
  } else {
    pts.push([x0, y0]);
  }
  if (ne) {
    pts.push([x1 - leg, y0]);
    pts.push([x1, y0 + leg]);
  } else {
    pts.push([x1, y0]);
  }
  if (se) {
    pts.push([x1, y1 - leg]);
    pts.push([x1 - leg, y1]);
  } else {
    pts.push([x1, y1]);
  }
  if (sw) {
    pts.push([x0 + leg, y1]);
    pts.push([x0, y1 - leg]);
  } else {
    pts.push([x0, y1]);
  }
  return pts;
}

/** A, B ... Z, AA, AB ... */
function rowName(index: number): string {
  let out = "";
  let k = index;
  while (true) {
    out = String.fromCharCode(65 + k % 26) + out;
    k = Math.floor(k / 26) - 1;
    if (k < 0) {
      break;
    }
  }
  return out;
}

/**
 * The inside of a well or tube in section, from its left rim at `(cx - halfTop, top)` to its right rim.
 *
 * The walls run to `edge`, where the shaped bottom begins, and the bottom reaches down to `low`.
 */
function cup(cx: number, top: number, halfTop: number, edge: number, halfEdge: number, low: number, family: string,
             n: number, fillet: number): Seg[] {
  const left = cx - halfEdge;
  const right = cx + halfEdge;
  const segs: Seg[] = [];
  if (family === "flat" || low - edge < 0.5) {
    segs.push([0, left, low]);
    segs.push([0, right, low]);
  } else if (family === "spheroid") {
    segs.push([0, left, edge]);
    segs.push([1, right, edge, halfEdge, low - edge, 0]);
  } else if (family === "filleted_flat") {
    const f = Math.min(fillet, halfEdge, low - edge);
    segs.push([0, left, low - f]);
    segs.push([1, left + f, low, f, f, 0]);
    segs.push([0, right - f, low]);
    segs.push([1, right, low - f, f, f, 0]);
  } else if (family === "patterned") {
    segs.push([0, left, edge]);
    const w = (right - left) / n;
    let i = 0;
    while (i < n) {
      segs.push([0, left + (i + 0.5) * w, low]);
      segs.push([0, left + (i + 1) * w, edge]);
      i += 1;
    }
  } else {
    segs.push([0, left, edge]);
    const drop = low - edge;
    if (fillet >= 0.5 && fillet < halfEdge && fillet < drop) {
      // The walls touch a circle of radius `fillet` that rests on `low`. `reach` is how far from the
      // rim they touch it, `across` and `down` where that is from the circle's center.
      const rise = drop - fillet;
      const span = halfEdge * halfEdge + rise * rise;
      const reach = root(span - fillet * fillet);
      const across = (fillet * (fillet * halfEdge + reach * rise)) / span;
      const down = (fillet * (reach * halfEdge - fillet * rise)) / span;
      segs.push([0, cx - across, low - fillet + down]);
      segs.push([1, cx + across, low - fillet + down, fillet, fillet, 0]);
    } else {
      segs.push([0, cx, low]);
    }
    segs.push([0, right, edge]);
  }
  segs.push([0, cx + halfTop, top]);
  return segs;
}

/** Where the wells, holes or tips of an item are, in mm from its back left corner. */
class Grid {
  length: number;
  width: number;
  rows: number;
  columns: number;
  columnPitch: number;
  rowPitch: number;
  x: number;
  y: number;

  constructor(rec: Rec, length: number, width: number) {
    this.length = length;
    this.width = width;
    this.rows = rec.count("rows", 8, 64);
    this.columns = rec.count("columns", 12, 96);
    this.columnPitch = 0.0;
    this.rowPitch = 0.0;
    if (this.columns > 1) {
      this.columnPitch = rec.num("column_pitch_mm", 108.0 / this.columns * length / 127.76);
    }
    if (this.rows > 1) {
      this.rowPitch = rec.num("row_pitch_mm", 72.0 / this.rows * width / 85.48);
    }
    this.x = rec.num("a1_center_x_mm", (length - (this.columns - 1) * this.columnPitch) / 2);
    this.y = rec.num("a1_center_y_mm", (width - (this.rows - 1) * this.rowPitch) / 2);
  }

  /** Whether a position's center is on the item. */
  on(col: number, row: number, length: number, width: number): boolean {
    const x = this.x + col * this.columnPitch;
    const y = this.y + row * this.rowPitch;
    return x > 0 && x < length && y > 0 && y < width;
  }

  /** The room one position has along X. */
  roomX(length: number): number {
    return this.columns > 1 ? this.columnPitch : length * 0.85;
  }

  roomY(width: number): number {
    return this.rows > 1 ? this.rowPitch : width * 0.85;
  }
}

/** Column numbers along the back and row letters down the left, as many as there is room for. */
function gridLabels(c: Canvas, g: Grid, s: number, x0: number, y0: number): void {
  if (g.rows * g.columns === 1) {
    return;
  }
  let step = 1;
  while (g.columns > 1 && g.columnPitch * s * step < 15) {
    step *= 2;
  }
  let i = 0;
  while (i < g.columns && (g.x + i * g.columnPitch) * s <= SPAN) {
    c.text((g.x + i * g.columnPitch) * s, y0 - 7, String(i + 1), "middle", "grey");
    i += step;
  }
  step = 1;
  while (g.rows > 1 && g.rowPitch * s * step < 13) {
    step *= 2;
  }
  i = 0;
  while (i < g.rows && (g.y + i * g.rowPitch) * s <= SPAN) {
    c.text(x0 - 7, (g.y + i * g.rowPitch) * s + 4, rowName(i), "end", "grey");
    i += step;
  }
}

/** Footprint, first position and pitch, around a view from above whose back left corner is at 0, 0. */
function gridDims(c: Canvas, g: Grid, s: number, length: number, width: number, halfX: number, halfY: number): void {
  const ax = g.x * s;
  const ay = g.y * s;
  c.h("a1_center_x_mm", 0, ax, 0, ay - halfY * s, "top", "left");
  if (g.columns > 1) {
    c.h("column_pitch_mm", ax, ax + g.columnPitch * s, ay - halfY * s, ay - halfY * s, "top");
  }
  c.v("a1_center_y_mm", 0, ay, 0, ax - halfX * s, "left");
  if (g.rows > 1) {
    c.v("row_pitch_mm", ay, ay + g.rowPitch * s, ax - halfX * s, ax - halfX * s, "left");
  }
  c.h("length_mm", 0, length * s, width * s, width * s, "bottom");
  c.v("width_mm", 0, width * s, length * s, length * s, "right");
}

/** A lid cut through the middle: a roof and two walls. */
function lidOutline(c: Canvas, x0: number, x1: number, top: number, bottom: number, wall: number, dash: boolean): void {
  c.poly(
    [
      [x0, bottom],
      [x0, top],
      [x1, top],
      [x1, bottom],
      [x1 - wall, bottom],
      [x1 - wall, top + wall],
      [x0 + wall, top + wall],
      [x0 + wall, bottom],
    ],
    dash ? "none" : "lid",
    1.2,
    dash,
  );
}

// Plates.

/** A plate's outlines from above and its levels, in mm. */
class Plan {
  semi: boolean;
  deck: boolean;
  length: number;
  width: number;
  topLength: number;
  topWidth: number;
  flangeLength: number;
  flangeWidth: number;
  skirtLength: number;
  skirtWidth: number;
  wallHeight: number;
  wallThickness: number;
  chimneyHeight: number;
  chimneyThickness: number;
  nw: boolean;
  ne: boolean;
  se: boolean;
  sw: boolean;

  constructor(rec: Rec) {
    const skirt = rec.word("skirt_type");
    this.semi = skirt === "semi-skirted";
    this.deck = this.semi || skirt === "unskirted";
    this.length = rec.num("length_mm", 127.76);
    this.width = rec.num("width_mm", 85.48);
    if (this.deck) {
      this.topLength = Math.min(this.length, rec.num("top_of_plate_length_mm", this.length));
      this.topWidth = Math.min(this.width, rec.num("top_of_plate_width_mm", this.width));
      this.flangeLength = this.skirtLength = this.topLength;
      this.flangeWidth = this.skirtWidth = this.topWidth;
    } else {
      this.flangeLength = Math.min(this.length, rec.num("top_of_flange_length_mm", this.length - 0.25));
      this.flangeWidth = Math.min(this.width, rec.num("top_of_flange_width_mm", this.width - 0.25));
      this.skirtLength = Math.min(this.flangeLength, rec.num("skirt_above_flange_length_mm", this.length - 2.5));
      this.skirtWidth = Math.min(this.flangeWidth, rec.num("skirt_above_flange_width_mm", this.width - 2.5));
      this.topLength = Math.min(this.skirtLength, rec.num("top_of_plate_length_mm", this.skirtLength - 0.5));
      this.topWidth = Math.min(this.skirtWidth, rec.num("top_of_plate_width_mm", this.skirtWidth - 0.5));
    }
    this.wallHeight = 0.0;
    this.wallThickness = 0.0;
    this.chimneyHeight = 0.0;
    this.chimneyThickness = 0.0;
    let h = rec.opt("perimeter_wall_height_mm");
    let t = rec.opt("perimeter_wall_thickness_mm");
    if (h !== null && t !== null && h > 0 && t > 0) {
      this.wallHeight = h;
      this.wallThickness = t;
    }
    h = rec.opt("well_chimney_height_mm");
    t = rec.opt("well_chimney_thickness_mm");
    if (h !== null && t !== null && h > 0 && t > 0) {
      this.chimneyHeight = h;
      this.chimneyThickness = t;
    }
    this.nw = rec.flag("nw_corner_notch");
    this.ne = rec.flag("ne_corner_notch");
    this.se = rec.flag("se_corner_notch");
    this.sw = rec.flag("sw_corner_notch");
  }
}

/** A plate's heights above its resting plane, in mm. */
class Levels {
  height: number;
  deck: number;
  wellTop: number;
  flange: number;
  skirtBottom: number;
  drop: number;
  deckThickness: number;
  under: number;
  projection: number;
  projectionLength: number;
  notchBottom: number;

  constructor(rec: Rec, plan: Plan) {
    this.height = rec.num("height_mm", 14.35);
    const rise = Math.min(Math.max(plan.wallHeight, plan.chimneyHeight), this.height * 0.8);
    this.deck = this.height - rise;
    this.wellTop = Math.min(this.height, this.deck + plan.chimneyHeight);
    this.flange = 0.0;
    this.skirtBottom = 0.0;
    this.drop = 0.0;
    if (plan.deck) {
      this.deckThickness = Math.min(rec.num("deck_thickness_mm", 1.0), this.deck);
      this.skirtBottom = this.deck - this.deckThickness;
      if (plan.semi) {
        this.drop = Math.min(rec.num0("semi_skirt_drop_mm", this.deck * 0.5), this.deck);
        this.skirtBottom = Math.min(this.skirtBottom, this.deck - this.drop);
      }
    } else {
      this.flange = Math.min(rec.num0("flange_height_mm", 2.41), this.deck * 0.9);
      this.deckThickness = Math.min(rec.num("deck_thickness_mm", 1.2), this.deck - this.flange);
    }
    this.under = this.deck - this.deckThickness;
    this.projection = 0.0;
    this.projectionLength = 0.0;
    const h = rec.opt("flange_center_projection_height_mm");
    const w = rec.opt("flange_center_projection_length_mm");
    if (!plan.deck && h !== null && w !== null && h > this.flange && w > 0) {
      this.projection = Math.min(h, this.deck);
      this.projectionLength = Math.min(w, plan.flangeLength);
    }
    this.notchBottom = 0.0;
    if (plan.nw || plan.ne || plan.se || plan.sw) {
      const lowest = plan.deck ? this.skirtBottom : this.flange;
      this.notchBottom = Math.max(0.0, this.height - rec.num0("notch_depth_mm", this.height - lowest));
    }
  }
}

/** A well seen from above: its opening, and what is on its floor. */
class Opening {
  shape: string;
  length: number;
  width: number;
  patterned: boolean;
  feature: string;

  constructor(rec: Rec, plan: Plan, g: Grid) {
    this.shape = rec.kind("well_opening_shape", "circular");
    const roomX = g.roomX(plan.topLength);
    const roomY = g.roomY(plan.topWidth);
    const fits = this.shape !== "rectangular";
    this.length = rec.num("well_length_mm", fits ? Math.min(roomX, roomY) * 0.75 : roomX * 0.75);
    const width = rec.opt("well_width_mm");
    if (width !== null && width > 0) {
      this.width = width;
    } else if (fits) {
      this.width = this.length;
    } else {
      this.width = rec.standIn("well_width_mm", roomY * 0.75);
    }
    this.length = Math.min(this.length, plan.topLength);
    this.width = Math.min(this.width, plan.topWidth);
    const bottom = rec.word("well_bottom_shape");
    this.patterned = (Object.hasOwn(BOTTOMS, bottom) ? BOTTOMS[bottom]! : "flat") === "patterned";
    this.feature = rec.word("floor_feature_shape");
  }
}

/** One well of a plate, in mm. Heights are above the plate's resting plane. */
class Well {
  shape: string;
  length: number;
  width: number;
  bottom: string;
  family: string;
  top: number;
  depth: number;
  inside: number;
  floor: number;
  outside: number;
  wall: number;
  edgeLength: number;
  edgeWidth: number;
  featuresX: number;
  featuresY: number;
  fillet: number;
  transition: number;

  constructor(rec: Rec, plan: Plan, lv: Levels, g: Grid) {
    const o = new Opening(rec, plan, g);
    this.shape = o.shape;
    this.length = o.length;
    this.width = o.width;
    this.bottom = rec.kind("well_bottom_shape", "flat");
    this.family = Object.hasOwn(BOTTOMS, this.bottom) ? BOTTOMS[this.bottom]! : "flat";
    this.top = lv.wellTop;
    const depth = rec.opt("well_depth_mm");
    const floor = rec.opt("well_bottom_elevation_mm");
    if (depth !== null && depth > 0) {
      this.depth = Math.min(depth, this.top);
    } else if (floor !== null && floor < this.top) {
      this.depth = this.top - floor;
    } else {
      this.depth = rec.standIn("well_depth_mm", this.top * 0.75);
    }
    this.inside = this.top - this.depth;
    const thickness = rec.opt("well_bottom_thickness_um");
    const clearance = rec.opt("well_bottom_clearance_mm");
    if (thickness !== null && thickness > 0) {
      this.floor = thickness / 1000;
    } else if (clearance !== null && clearance < this.inside) {
      this.floor = this.inside - clearance;
    } else {
      this.floor = rec.standIn("well_bottom_thickness_um", 1000.0) / 1000;
    }
    this.outside = Math.max(0.0, this.inside - this.floor);
    let wall = rec.num("well_wall_thickness_mm", WALL);
    if (g.columns > 1) {
      wall = Math.min(wall, (g.columnPitch - this.length - 0.3) / 2);
    }
    if (g.rows > 1) {
      wall = Math.min(wall, (g.rowPitch - this.width - 0.3) / 2);
    }
    this.wall = Math.max(0.2, wall);
    this.edgeLength = Math.min(this.length, rec.num("well_bottom_edge_length_mm", this.length));
    this.edgeWidth = Math.min(this.width, rec.num("well_bottom_edge_width_mm", this.width));
    this.featuresX = 1;
    this.featuresY = 1;
    if (this.family === "patterned") {
      if (o.feature !== "row_trough") {
        this.featuresX = rec.count("floor_columns", 1, 96);
      }
      if (o.feature !== "column_trough") {
        this.featuresY = rec.count("floor_rows", 1, 64);
      }
    }
    this.fillet = 0.0;
    if (this.family === "filleted_flat") {
      this.fillet = Math.min(rec.num("well_bottom_fillet_radius_mm", Math.min(this.edgeLength * 0.2, 1.5)), this.depth);
    } else if (this.bottom === "pcr") {
      // The cone of a PCR well is closed by a small dome. No field holds its radius.
      this.fillet = Math.min(this.edgeLength, this.edgeWidth) * PCR_TIP;
    }
    if (this.family === "flat") {
      this.transition = this.depth;
    } else {
      let rise: number;
      if (this.family === "filleted_flat") {
        rise = this.fillet;
      } else if (this.family === "patterned") {
        rise = Math.min(this.edgeLength / this.featuresX / 2, this.depth * 0.25);
      } else if (this.family === "spheroid") {
        rise = Math.min(this.edgeLength / 2, this.depth * 0.5);
      } else if (this.bottom === "pcr") {
        rise = this.depth * 0.65;
      } else {
        rise = Math.min(this.edgeLength / 2, this.depth * 0.4);
      }
      this.transition = Math.min(this.depth, rec.num("well_bottom_transition_depth_mm", this.depth - rise));
    }
  }

  /** Opening, bottom edge and features across a cut, with the opening no wider than `room`. */
  across(alongX: boolean, room: number): [number, number, number] {
    let opening = alongX ? this.length : this.width;
    const edge = alongX ? this.edgeLength : this.edgeWidth;
    if (room > 0) {
      opening = Math.min(opening, room - 0.2);
    }
    return [opening, Math.min(edge, opening), alongX ? this.featuresX : this.featuresY];
  }
}

/** A well's inside in section, around `cx`, from its left rim. The resting plane is at y = 0. */
function wellInside(w: Well, cx: number, s: number, opening: number, edge: number, n: number): Seg[] {
  return cup(
    cx, -w.top * s, opening / 2 * s, -(w.top - w.transition) * s, edge / 2 * s, -w.inside * s, w.family,
    Math.floor(n), w.fillet * s,
  );
}

/** The outside of a well that hangs under the deck, from the deck's underside on its left. Empty if it does not. */
function wellOutside(w: Well, under: number, cx: number, s: number, opening: number, edge: number, n: number): Seg[] {
  if (w.outside >= under - 0.15) {
    return [];
  }
  // The rounding inside, a wall further out. A cone that ends in a point inside does so outside too.
  const fillet = w.family === "filleted_flat" || w.fillet > 0 ? w.fillet + w.wall : 0.0;
  return cup(
    cx, -under * s, (opening / 2 + w.wall) * s, -Math.min(under, w.top - w.transition) * s, (edge / 2 + w.wall) * s,
    -w.outside * s, w.family, Math.floor(n), fillet * s,
  );
}

function plateTop(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const plan = new Plan(rec);
  const g = new Grid(rec, plan.length, plan.width);
  const s = Math.min(SPAN / plan.length, 400 / plan.width);
  c.scale = s;
  const length = plan.length * s;
  const width = plan.width * s;
  const leg = Math.min(NOTCH, plan.topWidth * 0.2) * s;
  if (!plan.deck) {
    c.rrect(0, 0, length, width, Math.min(3.18, plan.width * 0.1) * s, "flange");
    const w = rec.opt("flange_center_projection_length_mm");
    const h = rec.opt("flange_center_projection_height_mm");
    const flange = rec.opt("flange_height_mm");
    if (w !== null && h !== null && w > 0 && h > (flange !== null ? flange : 0.0)) {
      // The raised part of the flange, on both long sides.
      const band = (plan.width - plan.skirtWidth) / 2 * s;
      const x = (plan.length - Math.min(w, plan.flangeLength)) / 2 * s;
      if (band >= 1.5) {
        c.rect(x, 0, length - 2 * x, band, "shade", 0.8);
        c.rect(x, width - band, length - 2 * x, band, "shade", 0.8);
      }
    }
    const x = (plan.length - plan.skirtLength) / 2 * s;
    const y = (plan.width - plan.skirtWidth) / 2 * s;
    c.poly(chamfered(x, y, length - x, width - y, leg, plan.nw, plan.ne, plan.se, plan.sw));
  }
  const x0 = (plan.length - plan.topLength) / 2 * s;
  const y0 = (plan.width - plan.topWidth) / 2 * s;
  const x1 = length - x0;
  const y1 = width - y0;
  c.poly(chamfered(x0, y0, x1, y1, leg, plan.nw, plan.ne, plan.se, plan.sw));
  const notches: [string, boolean, Point, Point][] = [
    ["nw_corner_notch", plan.nw, [x0, y0 + leg], [x0 + leg, y0]],
    ["ne_corner_notch", plan.ne, [x1 - leg, y0], [x1, y0 + leg]],
    ["se_corner_notch", plan.se, [x1, y1 - leg], [x1 - leg, y1]],
    ["sw_corner_notch", plan.sw, [x0 + leg, y1], [x0, y1 - leg]],
  ];
  for (const [key, on, a, b] of notches) {
    if (on) {
      c.poly([a, b], "none", 2.4, false, false, key);
    }
  }
  if (plan.wallThickness > 0) {
    const t = plan.wallThickness * s;
    c.rect(x0 + t, y0 + t, x1 - x0 - 2 * t, y1 - y0 - 2 * t, "none", 0.8);
  }
  const w = new Opening(rec, plan, g);
  const thin = g.roomX(plan.topLength) * s >= 12 ? 1.0 : 0.6;
  const ring = plan.chimneyThickness * s;
  let row = 0;
  while (row < g.rows) {
    let col = 0;
    while (col < g.columns) {
      if (g.on(col, row, plan.length, plan.width)) {
        opening(c, (g.x + col * g.columnPitch) * s, (g.y + row * g.rowPitch) * s, w, s, ring, thin);
      }
      col += 1;
    }
    row += 1;
  }
  floorPattern(c, rec, g, w, s);
  gridLabels(c, g, s, 0, 0);
  gridDims(c, g, s, plan.length, plan.width, w.length / 2, w.width / 2);
  c.caption = "From above, row A at the back";
  return [c];
}

/** One well opening from above, with its chimney around it. */
function opening(c: Canvas, x: number, y: number, w: Opening | Well, s: number, ring: number, thin: number): void {
  const a = w.length / 2 * s;
  const b = w.width / 2 * s;
  if (w.shape === "circular") {
    const r = Math.min(a, b);
    if (ring > 0) {
      c.circle(x, y, r + ring, "body", thin);
    }
    c.circle(x, y, r, "cavity", thin);
  } else if (w.shape === "diamond") {
    if (ring > 0) {
      const k = ring * 1.41;
      c.poly([[x, y - b - k], [x + a + k, y], [x, y + b + k], [x - a - k, y]], "body", thin);
    }
    c.poly([[x, y - b], [x + a, y], [x, y + b], [x - a, y]], "cavity", thin);
  } else {
    const radius = c.rec.opt("well_opening_corner_radius_mm");
    const r = radius !== null ? radius * s : 0.0;
    if (ring > 0) {
      c.rrect(x - a - ring, y - b - ring, 2 * (a + ring), 2 * (b + ring), r > 0 ? r + ring : 0, "body", thin);
    }
    c.rrect(x - a, y - b, 2 * a, 2 * b, r, "cavity", thin);
  }
}

/** The features on the floor of each cavity of a reservoir, and where they are in a single cavity. */
function floorPattern(c: Canvas, rec: Rec, g: Grid, w: Opening, s: number): void {
  if (!w.patterned) {
    return;
  }
  const columns = w.feature === "row_trough" ? 1 : rec.count("floor_columns", 1, 96);
  const rows = w.feature === "column_trough" ? 1 : rec.count("floor_rows", 1, 64);
  const pitchX = rec.opt("floor_column_pitch_mm");
  const pitchY = rec.opt("floor_row_pitch_mm");
  const px = (pitchX !== null && pitchX > 0 && columns > 1 ? pitchX : w.length / columns) * s;
  const py = (pitchY !== null && pitchY > 0 && rows > 1 ? pitchY : w.width / rows) * s;
  const firstX = rec.opt("floor_first_center_x_mm");
  const firstY = rec.opt("floor_first_center_y_mm");
  if (Math.min(px, py) < 5) {
    return;
  }
  let row = 0;
  while (row < g.rows) {
    let col = 0;
    while (col < g.columns) {
      if (!g.on(col, row, g.length, g.width)) {
        col += 1;
        continue;
      }
      const left = (g.x + col * g.columnPitch - w.length / 2) * s;
      const top = (g.y + row * g.rowPitch - w.width / 2) * s;
      const fx = left + (firstX !== null ? firstX * s : px / 2);
      const fy = top + (firstY !== null ? firstY * s : py / 2);
      let i = 0;
      while (i < rows) {
        let j = 0;
        while (j < columns) {
          const x = fx + j * px;
          const y = fy + i * py;
          const hx = Math.min(px / 2, x - left, left + w.length * s - x);
          const hy = Math.min(py / 2, y - top, top + w.width * s - y);
          if (hx <= 0 || hy <= 0) {
            // nothing to draw
          } else if (w.feature === "row_trough") {
            c.line(left, y, left + w.length * s, y, "shade");
          } else if (w.feature === "column_trough") {
            c.line(x, top, x, top + w.width * s, "shade");
          } else {
            c.line(x - hx, y - hy, x + hx, y + hy, "shade");
            c.line(x - hx, y + hy, x + hx, y - hy, "shade");
            c.circle(x, y, 1.5, "shade", 0.5);
          }
          j += 1;
        }
        i += 1;
      }
      if (g.rows * g.columns === 1) {
        c.h("floor_first_center_x_mm", left, fx, top, fy, "top", "left");
        c.v("floor_first_center_y_mm", top, fy, left, fx, "left");
        if (columns > 1) {
          c.h("floor_column_pitch_mm", fx, fx + px, fy, fy, "top");
        }
        if (rows > 1) {
          c.v("floor_row_pitch_mm", fy, fy + py, fx, fx, "left");
        }
      }
      col += 1;
    }
    row += 1;
  }
}

/** How far in from the footprint a skirt's outside face is at height `z`, given its insets at both ends. */
function edge(lv: Levels, base: number, top: number, z: number): number {
  if (lv.height - lv.flange <= 0) {
    return top;
  }
  return base + (top - base) * (z - lv.flange) / (lv.height - lv.flange);
}

/**
 * A plate from outside, standing `z0` mm above the plane with its left end at `x0` px.
 *
 * From the front the length runs across; from the left end the width does, with row A on the left.
 * Returns the px of the top face's two ends.
 */
function elevation(c: Canvas, rec: Rec, plan: Plan, lv: Levels, g: Grid, alongX: boolean, s: number, x0: number,
                   z0: number, lid: boolean): [number, number] {
  const size = alongX ? plan.length : plan.width;
  const flange = (size - (alongX ? plan.flangeLength : plan.flangeWidth)) / 2;
  const skirt = (size - (alongX ? plan.skirtLength : plan.skirtWidth)) / 2;
  const top = (size - (alongX ? plan.topLength : plan.topWidth)) / 2;
  const count = alongX ? g.columns : g.rows;
  const first = alongX ? g.x : g.y;
  const pitch = alongX ? g.columnPitch : g.rowPitch;

  function x(v: number): number {
    return x0 + v * s;
  }

  function y(z: number): number {
    return -(z0 + z) * s;
  }

  const bodyTop = plan.wallThickness > 0 ? lv.height : lv.deck;
  if (plan.deck) {
    const w = new Well(rec, plan, lv, g);
    const cut = w.across(alongX, pitch);
    let i = 0;
    while (i < count) {
      const cx = x(first + i * pitch);
      const outside = wellOutside(w, lv.under, cx, s, cut[0], cut[1], cut[2]);
      if (
        outside.length > 0
        && first + i * pitch - cut[0] / 2 >= top
        && first + i * pitch + cut[0] / 2 <= size - top
      ) {
        const shifted: Seg[] = [];
        for (const seg of outside) {
          const moved = [...seg];
          moved[2] = seg[2]! - z0 * s;
          shifted.push(moved);
        }
        c.path([cx - (cut[0] / 2 + w.wall) * s, y(lv.under)], shifted);
      }
      i += 1;
    }
    c.poly([[x(top), y(lv.skirtBottom)], [x(top), y(bodyTop)], [x(size - top), y(bodyTop)],
            [x(size - top), y(lv.skirtBottom)]]);
  } else {
    const pts: Point[] = [[x(0), y(0)], [x(flange), y(lv.flange)]];
    if (lv.projection > 0 && alongX) {
      const mid = size / 2;
      const half = lv.projectionLength / 2;
      pts.push([x(mid - half), y(lv.flange)], [x(mid - half), y(lv.projection)], [x(mid + half), y(lv.projection)],
               [x(mid + half), y(lv.flange)]);
    }
    pts.push([x(size - flange), y(lv.flange)], [x(size), y(0)]);
    c.poly([[x(skirt), y(lv.flange)], [x(top), y(bodyTop)], [x(size - top), y(bodyTop)],
            [x(size - skirt), y(lv.flange)]]);
    c.poly(pts, "flange");
  }
  if (plan.chimneyThickness > 0 && plan.wallThickness === 0) {
    const o = new Opening(rec, plan, g);
    const half = (alongX ? o.length : o.width) / 2 + plan.chimneyThickness;
    let i = 0;
    while (i < count) {
      const cx = first + i * pitch;
      if (cx - half >= top && cx + half <= size - top) {
        c.rect(x(cx - half), y(lv.height), 2 * half * s, (lv.height - lv.deck) * s, "body", 0.8);
      }
      i += 1;
    }
  }
  // Corner notches: the two this side shows, shaded as far down as they reach.
  const left = alongX ? plan.sw : plan.nw;
  const right = alongX ? plan.se : plan.sw;
  const leg = Math.min(NOTCH, plan.topWidth * 0.2);
  const low = Math.max(lv.notchBottom, plan.deck ? lv.skirtBottom : lv.flange);
  const corners: [boolean, number, number][] = [[left, 1, 0.0], [right, -1, size]];
  for (const [on, sign, at] of corners) {
    if (on && low < bodyTop) {
      const a = edge(lv, skirt, top, bodyTop);
      const b = edge(lv, skirt, top, low);
      c.poly([[x(at + sign * a), y(bodyTop)], [x(at + sign * (a + leg)), y(bodyTop)],
              [x(at + sign * (a + leg)), y(low)], [x(at + sign * b), y(low)]], "shade", 0.8);
    }
  }
  if (lid) {
    const lidded = rec.opt("lidded_height_mm");
    if (lidded !== null && lidded > lv.height) {
      const bottom = Math.max(plan.deck ? lv.skirtBottom : lv.flange + 0.8, lv.height - 6.5);
      lidOutline(c, x(top - 1.4), x(size - top + 1.4), y(lidded), y(bottom), WALL * s, true);
    }
  }
  return [x(top), x(size - top)];
}

function plateSide(rec: Rec, pal: Readonly<Record<string, string>>, alongX: boolean): Canvas[] {
  const c = new Canvas(rec, pal);
  const plan = new Plan(rec);
  const lv = new Levels(rec, plan);
  const g = new Grid(rec, plan.length, plan.width);
  const lidded = rec.opt("lidded_height_mm");
  const lid = lidded !== null && lidded > lv.height;
  const s = Math.min(SPAN / Math.max(plan.length, plan.width), TALL / (lidded !== null && lid ? lidded : lv.height));
  c.scale = s;
  const size = (alongX ? plan.length : plan.width) * s;
  const axis = alongX ? "length" : "width";
  c.plane(0, -60, size + 60);
  const ends = elevation(c, rec, plan, lv, g, alongX, s, 0, 0, true);
  const top = -lv.height * s;
  const flange = -lv.flange * s;
  const f = (size - (alongX ? plan.flangeLength : plan.flangeWidth) * s) / 2;
  const k = (size - (alongX ? plan.skirtLength : plan.skirtWidth) * s) / 2;
  if (plan.deck) {
    c.h("top_of_plate_" + axis + "_mm", ends[0], ends[1], top, top, "top");
  } else {
    c.h("top_of_plate_" + axis + "_mm", ends[0], ends[1], top, top, "top");
    c.h("skirt_above_flange_" + axis + "_mm", k, size - k, flange, flange, "top");
    c.h("top_of_flange_" + axis + "_mm", f, size - f, flange, flange, "top");
  }
  if (alongX && lv.projection > 0) {
    const half = lv.projectionLength / 2 * s;
    c.h("flange_center_projection_length_mm", size / 2 - half, size / 2 + half, -lv.projection * s,
        -lv.projection * s, "top");
  }
  c.h(axis + "_mm", 0, size, 0, 0, "bottom");
  const gripZ = rec.opt("default_grip_offset_mm");
  if (gripZ !== null && gripZ > 0 && gripZ < lv.height && alongX) {
    const inset = !plan.deck ? edge(lv, k / s, ends[0] / s, Math.max(gripZ, lv.flange)) * s : ends[0];
    grip(c, inset, size - inset, -gripZ * s);
    c.v("default_grip_offset_mm", -gripZ * s, 0, inset - 26, 0, "left");
  }
  if (lid && alongX && lidded !== null) {
    const pads = rec.opt("default_lid_grip_offset_mm");
    if (pads !== null && pads > 0 && pads < lidded) {
      grip(c, ends[0] - 1.4 * s, ends[1] + 1.4 * s, -pads * s);
      c.v("default_lid_grip_offset_mm", -pads * s, 0, ends[0] - 1.4 * s - 26, 0, "left");
    }
  }
  if (!plan.deck && lv.flange > 0) {
    c.v("flange_height_mm", flange, 0, size - f, size, "right");
  }
  if (alongX && lv.projection > 0) {
    c.v("flange_center_projection_height_mm", -lv.projection * s, 0, size / 2 + lv.projectionLength / 2 * s, size,
        "right");
  }
  if (lv.drop > 0) {
    c.v("semi_skirt_drop_mm", -lv.deck * s, -lv.skirtBottom * s, ends[0], ends[0], "left");
  }
  if (plan.nw || plan.ne || plan.se || plan.sw) {
    c.v("notch_depth_mm", top, -lv.notchBottom * s, ends[0], ends[0], "left");
  }
  c.v("height_mm", top, 0, ends[1], size, "right");
  if (lid && lidded !== null) {
    c.v("lidded_height_mm", -lidded * s, 0, ends[1] + 1.4 * s, size, "right");
  }
  if (alongX) {
    c.caption = "From the front" + (lid ? ", lid dashed" : "");
  } else {
    c.text(0, 28, "Back, row A", "start", "grey");
    c.text(size, 28, "Front", "end", "grey");
    c.caption = "From the left end" + (lid ? ", lid dashed" : "");
  }
  return [c];
}

/**
 * A plate cut along its length through the first row. The resting plane is at y = 0.
 *
 * With `stub` above 0 only one well is drawn, with that much deck either side of it and the cut ends left open.
 */
function section(c: Canvas, rec: Rec, plan: Plan, lv: Levels, g: Grid, w: Well, s: number, stub: number): void {
  const size = plan.length;
  const top = (size - plan.topLength) / 2;
  const skirt = (size - plan.skirtLength) / 2;
  const flange = (size - plan.flangeLength) / 2;
  const cut = w.across(true, g.columnPitch);
  const half = cut[0] / 2;
  const ring = plan.chimneyThickness;

  function x(v: number): number {
    return v * s;
  }

  function y(z: number): number {
    return -z * s;
  }

  const centers: number[] = [];
  let left: number;
  let right: number;
  if (stub > 0) {
    centers.push(0.0);
    left = -half - ring - stub;
    right = half + ring + stub;
  } else {
    left = top + (plan.wallThickness > 0 ? plan.wallThickness : WALL);
    right = size - left;
    let i = 0;
    while (i < g.columns) {
      const cx = g.x + i * g.columnPitch;
      if (cx - half - ring >= left && cx + half + ring <= right) {
        centers.push(cx);
      }
      i += 1;
    }
  }
  // Down the outside on the left, across the top, and up the outside on the right.
  const segs: Seg[] = [];
  let start: Point;
  if (stub > 0) {
    start = [x(left), y(lv.under)];
    segs.push([0, x(left), y(lv.deck)]);
  } else if (plan.deck) {
    start = [x(top), y(lv.skirtBottom)];
    segs.push([0, x(top), y(plan.wallThickness > 0 ? lv.height : lv.deck)]);
  } else {
    start = [x(0), y(0)];
    segs.push([0, x(flange), y(lv.flange)]);
    segs.push([0, x(skirt), y(lv.flange)]);
    segs.push([0, x(top), y(plan.wallThickness > 0 ? lv.height : lv.deck)]);
  }
  if (stub === 0 && plan.wallThickness > 0) {
    segs.push([0, x(left), y(lv.height)]);
    segs.push([0, x(left), y(lv.deck)]);
  }
  for (const cx of centers) {
    if (ring > 0) {
      segs.push([0, x(cx - half - ring), y(lv.deck)]);
      segs.push([0, x(cx - half - ring), y(w.top)]);
    }
    segs.push([0, x(cx - half), y(w.top)]);
    segs.push(...wellInside(w, x(cx), s, cut[0], cut[1], cut[2]));
    if (ring > 0) {
      segs.push([0, x(cx + half + ring), y(w.top)]);
      segs.push([0, x(cx + half + ring), y(lv.deck)]);
    }
  }
  if (stub > 0) {
    segs.push([0, x(right), y(lv.deck)]);
    segs.push([0, x(right), y(lv.under)]);
  } else {
    if (plan.wallThickness > 0) {
      segs.push([0, x(right), y(lv.deck)]);
      segs.push([0, x(right), y(lv.height)]);
    }
    segs.push([0, x(size - top), y(plan.wallThickness > 0 ? lv.height : lv.deck)]);
    if (plan.deck) {
      segs.push([0, x(size - top), y(lv.skirtBottom)]);
      if (lv.skirtBottom < lv.under) {
        segs.push([0, x(size - top - WALL), y(lv.skirtBottom)]);
        segs.push([0, x(size - top - WALL), y(lv.under)]);
      }
    } else {
      const step = Math.min(WALL, skirt - flange);
      const inner = Math.min(lv.flange + step, lv.under);
      segs.push([0, x(size - skirt), y(lv.flange)]);
      segs.push([0, x(size - flange), y(lv.flange)]);
      segs.push([0, x(size), y(0)]);
      segs.push([0, x(size - WALL), y(0)]);
      segs.push([0, x(size - flange - WALL), y(Math.min(lv.flange, lv.under))]);
      segs.push([0, x(size - skirt - WALL), y(inner)]);
      segs.push([0, x(size - top - WALL), y(lv.under)]);
    }
  }
  // Back along the underside, round the outside of each well.
  let i = centers.length - 1;
  while (i >= 0) {
    const cx = centers[i]!;
    const outside = wellOutside(w, lv.under, x(cx), s, cut[0], cut[1], cut[2]);
    if (outside.length > 0) {
      segs.push([0, x(cx + half + w.wall), y(lv.under)]);
      segs.push(...reversed([x(cx - half - w.wall), y(lv.under)], outside));
    }
    i -= 1;
  }
  if (stub === 0) {
    if (plan.deck) {
      if (lv.skirtBottom < lv.under) {
        segs.push([0, x(top + WALL), y(lv.under)]);
        segs.push([0, x(top + WALL), y(lv.skirtBottom)]);
      }
    } else {
      const step = Math.min(WALL, skirt - flange);
      segs.push([0, x(top + WALL), y(lv.under)]);
      segs.push([0, x(skirt + WALL), y(Math.min(lv.flange + step, lv.under))]);
      segs.push([0, x(flange + WALL), y(Math.min(lv.flange, lv.under))]);
      segs.push([0, x(WALL), y(0)]);
    }
  }
  c.path(start, segs);
}

function plateCrossSection(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const plan = new Plan(rec);
  const lv = new Levels(rec, plan);
  const g = new Grid(rec, plan.length, plan.width);
  const w = new Well(rec, plan, lv, g);
  const s = Math.min(SPAN / Math.max(plan.length, plan.width), TALL / lv.height);
  c.scale = s;
  const size = plan.length * s;
  c.plane(0, -60, size + 60);
  section(c, rec, plan, lv, g, w, s, 0);
  const top = (plan.length - plan.topLength) / 2 * s;
  const first = g.x * s;
  const last = (g.x + (g.columns - 1) * g.columnPitch) * s;
  const half = w.across(true, g.columnPitch)[0] / 2 * s;
  c.h("a1_center_x_mm", 0, first, !plan.deck ? 0 : -lv.deck * s, -w.top * s, "top", "left");
  if (g.columns > 1) {
    c.h("column_pitch_mm", first, first + g.columnPitch * s, -w.top * s, -w.top * s, "top");
  }
  c.h("length_mm", 0, size, 0, 0, "bottom");
  if (plan.wallThickness > 0) {
    c.v("perimeter_wall_height_mm", -lv.height * s, -lv.deck * s, top, top, "left");
  }
  if (plan.chimneyThickness > 0) {
    c.v("well_chimney_height_mm", -w.top * s, -lv.deck * s, first - half, top, "left");
  }
  if (lv.drop > 0) {
    c.v("semi_skirt_drop_mm", -lv.deck * s, -lv.skirtBottom * s, top, top, "left");
  }
  c.v("well_bottom_clearance_mm", -w.outside * s, 0, first, 0, "left");
  c.v("well_bottom_elevation_mm", -w.inside * s, 0, first, 0, "left");
  c.v("well_depth_mm", -w.top * s, -w.inside * s, last + half, size, "right");
  if (!plan.deck && lv.flange > 0) {
    c.v("flange_height_mm", -lv.flange * s, 0, size, size, "right");
  }
  c.v("height_mm", -lv.height * s, 0, size - top, size, "right");
  c.caption = "Cut along the length through row A";
  return [c];
}

function plateWell(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const plan = new Plan(rec);
  const lv = new Levels(rec, plan);
  const g = new Grid(rec, plan.length, plan.width);
  const w = new Well(rec, plan, lv, g);
  const cut = w.across(true, g.columnPitch);
  const stub = Math.max(1.5, Math.min(4.0, cut[0] * 0.3));
  const reach = cut[0] + 2 * (plan.chimneyThickness + stub);
  let s = Math.min(60.0, 300 / reach, 320 / lv.height);
  c.scale = s;
  const half = cut[0] / 2 * s;
  const edge = cut[1] / 2 * s;
  const out = (cut[0] / 2 + plan.chimneyThickness + stub) * s;
  const top = -w.top * s;
  const turn = -(w.top - w.transition) * s;
  const inside = -w.inside * s;
  const outside = -w.outside * s;
  c.plane(0, -out - 30, out + 30);
  section(c, rec, plan, lv, g, w, s, stub);
  c.h("well_length_mm", -half, half, top, top, "top");
  if (plan.chimneyThickness > 0) {
    c.h("well_chimney_thickness_mm", -half - plan.chimneyThickness * s, -half, top, top, "top", "left");
  }
  if (w.family !== "flat" || cut[1] < cut[0]) {
    c.hAt("well_bottom_edge_length_mm", -edge, edge, turn);
  }
  const hangs = w.outside < lv.under - 0.15;
  if (hangs) {
    const mid = (turn - lv.under * s) / 2;
    c.hAt("well_wall_thickness_mm", -half - w.wall * s, -half, mid, "left");
  }
  if (w.family === "filleted_flat") {
    // The radius the corner is drawn with: no more than half the bottom edge, or the room under the walls.
    const f = Math.min(w.fillet * s, edge, inside - turn);
    c.note("well_bottom_fillet_radius_mm", -edge + f * 0.3, inside - f * 0.3, -edge + f + 16, inside - f - 22,
           "start", true, f);
  }
  if (plan.chimneyThickness > 0) {
    c.v("well_chimney_height_mm", top, -lv.deck * s, -half - plan.chimneyThickness * s, -out, "left");
  }
  c.v("deck_thickness_mm", -lv.deck * s, -lv.under * s, -out, -out, "left");
  c.v("well_bottom_thickness_um", inside, outside, 0, -out, "left");
  c.v("well_bottom_clearance_mm", outside, 0, 0, -out, "left");
  if (w.family !== "flat") {
    c.v("well_bottom_transition_depth_mm", top, turn, half, out, "right");
  }
  c.v("well_depth_mm", top, inside, half, out, "right");
  c.v("well_bottom_elevation_mm", inside, 0, 0, out, "right");
  c.caption = "One well, cut through the middle";

  // The same well from above, with the outline of where its shaped bottom begins.
  const p = new Canvas(rec, pal);
  s = Math.min(s, 300 / (Math.max(w.length, w.width) + 2 * plan.chimneyThickness));
  p.scale = s;
  const a = w.length / 2 * s;
  const b = w.width / 2 * s;
  opening(p, 0, 0, w, s, plan.chimneyThickness * s, 1.2);
  const ea = w.edgeLength / 2 * s;
  const eb = w.edgeWidth / 2 * s;
  const inner = w.edgeLength < w.length - 0.05 || w.edgeWidth < w.width - 0.05;
  if (inner) {
    if (w.shape === "circular") {
      const r = Math.min(ea, eb);
      p.path([-r, 0], [[1, r, 0, r, r, 1], [1, -r, 0, r, r, 1]], "none", 1.0, true);
    } else if (w.shape === "diamond") {
      p.poly([[0, -eb], [ea, 0], [0, eb], [-ea, 0]], "none", 1.0, true);
    } else {
      p.rect(-ea, -eb, 2 * ea, 2 * eb, "none", 1.0, true);
    }
    p.vAt("well_bottom_edge_width_mm", -eb, eb, 0, "right");
  }
  const square = w.shape === "rectangular" || w.shape === "square";
  p.h("well_length_mm", -a, a, square ? -b : 0, square ? -b : 0, "top");
  p.v("well_width_mm", -b, b, square ? a : 0, square ? a : 0, "right");
  const radius = rec.opt("well_opening_corner_radius_mm");
  if (radius !== null && radius > 0 && w.shape !== "circular" && w.shape !== "diamond") {
    const k = radius * s * 0.29;
    p.note("well_opening_corner_radius_mm", -a + k, b - k, -a - 10, b + 26, "start", true, radius * s);
  }
  p.caption = "From above" + (inner ? ", dashed where the bottom begins" : "");
  return [c, p];
}

function plateStacked(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const plan = new Plan(rec);
  const lv = new Levels(rec, plan);
  const g = new Grid(rec, plan.length, plan.width);
  const pitch = rec.num("stack_pitch_mm", Math.max(lv.height - 1.3, lv.height * 0.5));
  const lidded = rec.opt("lidded_height_mm");
  const step = rec.opt("lidded_stack_pitch_mm");
  const lids = (lidded !== null && lidded > lv.height) || (step !== null && step > 0);
  let tall = lv.height;
  let rise = 0.0;
  if (lids) {
    tall = lidded !== null && lidded > lv.height ? lidded : rec.standIn("lidded_height_mm", lv.height + 2);
    rise = step !== null && step > 0 ? step : rec.standIn("lidded_stack_pitch_mm", tall - 0.5);
  }
  const s = Math.min(SPAN / Math.max(plan.length, plan.width), TALL / Math.max(2 * pitch + lv.height, rise + tall));
  c.scale = s;
  const size = plan.length * s;
  c.plane(0, -30, size + 30);
  let i = 2;
  let ends: [number, number] = [0.0, 0.0];
  while (i >= 0) {
    ends = elevation(c, rec, plan, lv, g, true, s, 0, i * pitch, false);
    i -= 1;
  }
  c.v("stack_pitch_mm", -2 * pitch * s, -pitch * s, size, size, "right");
  c.v("stack_pitch_mm", -pitch * s, 0, size, size, "right");
  c.v("height_mm", -(2 * pitch + lv.height) * s, -2 * pitch * s, ends[0], 0, "left");
  c.caption = "Three plates, no lids";
  const panels = [c];
  if (lids) {
    const p = new Canvas(rec, pal);
    p.scale = s;
    p.plane(0, -30, size + 30);
    i = 1;
    while (i >= 0) {
      ends = elevation(p, rec, plan, lv, g, true, s, 0, i * rise, false);
      const bottom = Math.max(plan.deck ? lv.skirtBottom : lv.flange + 0.8, lv.height - 6.5);
      lidOutline(p, ends[0] - 1.4 * s, ends[1] + 1.4 * s, -(i * rise + tall) * s, -(i * rise + bottom) * s,
                 WALL * s, false);
      i -= 1;
    }
    p.v("lidded_stack_pitch_mm", -rise * s, 0, size, size, "right");
    p.v("lidded_height_mm", -(rise + tall) * s, -rise * s, ends[0] - 1.4 * s, 0, "left");
    p.caption = "Two plates with lids";
    panels.push(p);
  }
  return panels;
}

// Lids.

function lidTop(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const length = rec.num("length_mm", 127.76);
  const width = rec.num("width_mm", 85.48);
  const innerLength = Math.min(length, rec.num("inner_length_mm", length - 2 * WALL));
  const innerWidth = Math.min(width, rec.num("inner_width_mm", width - 2 * WALL));
  const s = Math.min(SPAN / length, 400 / width);
  c.scale = s;
  const leg = Math.min(NOTCH, width * 0.2) * s;
  const nw = rec.flag("nw_corner_notch");
  const ne = rec.flag("ne_corner_notch");
  const se = rec.flag("se_corner_notch");
  const sw = rec.flag("sw_corner_notch");
  const x1 = length * s;
  const y1 = width * s;
  c.poly(chamfered(0, 0, x1, y1, leg, nw, ne, se, sw), "lid");
  const notches: [string, boolean, Point, Point][] = [
    ["nw_corner_notch", nw, [0.0, leg], [leg, 0.0]],
    ["ne_corner_notch", ne, [x1 - leg, 0.0], [x1, leg]],
    ["se_corner_notch", se, [x1, y1 - leg], [x1 - leg, y1]],
    ["sw_corner_notch", sw, [leg, y1], [0.0, y1 - leg]],
  ];
  for (const [key, on, a, b] of notches) {
    if (on) {
      c.poly([a, b], "none", 2.4, false, false, key);
    }
  }
  const x = (length - innerLength) / 2 * s;
  const y = (width - innerWidth) / 2 * s;
  c.rect(x, y, x1 - 2 * x, y1 - 2 * y, "none", 1.0, true);
  c.h("inner_length_mm", x, x1 - x, y, y, "top");
  c.h("length_mm", 0, x1, y1, y1, "bottom");
  c.v("inner_width_mm", y, y1 - y, x, x, "left");
  c.v("width_mm", 0, y1, x1, x1, "right");
  c.caption = "From above as it sits on the item, opening dashed";
  return [c];
}

function lidCrossSection(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const length = rec.num("length_mm", 127.76);
  const height = rec.num("height_mm", 8.0);
  const innerLength = Math.min(length - 0.4, rec.num("inner_length_mm", length - 2 * WALL));
  const depth = Math.min(height - 0.2, rec.num("inner_depth_mm", height - WALL));
  const pitch = rec.opt("stack_pitch_mm");
  const s = Math.min(SPAN / length, TALL / (height + (pitch !== null ? pitch : 0.0)));
  c.scale = s;
  const x1 = length * s;
  const wall = (length - innerLength) / 2 * s;
  const top = -height * s;
  const roof = -depth * s;
  c.plane(0, -60, x1 + 60, "Lid resting plane");
  if (pitch !== null && pitch > 0) {
    c.poly(
      [[0, -pitch * s], [0, top - pitch * s], [x1, top - pitch * s], [x1, -pitch * s]], "none", 1.0, true, false
    );
    c.v("stack_pitch_mm", top - pitch * s, top, x1, x1, "right");
  }
  c.poly([[0, 0], [0, top], [x1, top], [x1, 0], [x1 - wall, 0], [x1 - wall, roof], [wall, roof], [wall, 0]], "lid");
  const gripZ = rec.opt("default_grip_offset_mm");
  if (gripZ !== null && gripZ > 0 && gripZ < height) {
    grip(c, 0, x1, -gripZ * s);
    c.v("default_grip_offset_mm", -gripZ * s, 0, -26, 0, "left");
  }
  c.h("length_mm", 0, x1, top, top, "top");
  c.h("inner_length_mm", wall, x1 - wall, 0, 0, "bottom");
  c.v("height_mm", top, 0, 0, 0, "left");
  c.v("inner_depth_mm", roof, 0, x1 / 2, x1, "right");
  c.caption = "Cut along the length, open side down" + (pitch ? ", the next lid of a stack dashed" : "");
  return [c];
}

// Tubes.

/**
 * A tube's wall and bottom in section, inside or outside, from `(cx - half, top)` round to `(cx + half, top)`.
 *
 * The wall runs straight to `edge`, where the shaped bottom begins, and the bottom reaches down to `low`.
 * A conical bottom ends in a rounded tip `tipHalf` wide on each side of the axis and `tipHigh` tall.
 */
function tubeCup(cx: number, top: number, half: number, edge: number, low: number, family: string, tipHalf: number,
                 tipHigh: number): Seg[] {
  const left = cx - half;
  const right = cx + half;
  const segs: Seg[] = [];
  if (family === "spheroid" && low - edge >= 0.5) {
    segs.push([0, left, edge]);
    segs.push([1, right, edge, half, low - edge, 0]);
  } else if (family === "conical" && low - edge >= 0.5) {
    segs.push([0, left, edge]);
    if (tipHalf >= 0.5 && tipHigh >= 0.5) {
      segs.push([0, cx - tipHalf, low - tipHigh]);
      segs.push([1, cx + tipHalf, low - tipHigh, tipHalf, tipHigh, 0]);
    } else {
      segs.push([0, cx, low]);
    }
    segs.push([0, right, edge]);
  } else {
    segs.push([0, left, low]);
    segs.push([0, right, low]);
  }
  segs.push([0, right, top]);
  return segs;
}

function tubeCrossSection(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const bore = rec.opt("inner_diameter_mm");
  const outer = rec.num("outer_diameter_mm", bore !== null && bore > 0 ? bore + 2 * WALL * 0.9 : 10.0);
  const height = rec.num("height_mm", outer * 4);
  const inner = Math.min(outer - 0.3, rec.num("inner_diameter_mm", outer - 2 * WALL * 0.9));
  const skirt = Math.min(rec.opt("skirt_height_mm") || 0.0, height * 0.6);
  const shape = rec.kind("bottom_shape", "round");
  let family = Object.hasOwn(BOTTOMS, shape) ? BOTTOMS[shape]! : "flat";
  if (family === "patterned") {
    family = "conical";
  } else if (family !== "spheroid" && family !== "conical") {
    family = "flat";
  }
  const depth = Math.min(height - 0.2, rec.num("inner_depth_mm", height - Math.max(skirt, 0.0) - WALL));
  // The shaped bottom: how tall it is, and the tip a conical one ends in. A narrow tube tapers over a longer way.
  // On a tube that stands on a skirt it begins where the skirt ends.
  const micro = inner <= 11.5;
  let bulge = 0.0;
  let tip = 0.0;
  let tipHigh = 0.0;
  if (family !== "flat") {
    const standing = skirt - (height - depth);
    let typical: number;
    if (skirt > 0 && standing > 0) {
      typical = standing;
    } else if (family === "spheroid") {
      typical = Math.min(inner / 2, depth * 0.5);
    } else {
      typical = Math.min(inner * (micro ? 1.8 : 0.8), depth * 0.5);
    }
    // A depth of 0 is a bottom that begins at the rim.
    bulge = depth - rec.num0("bottom_transition_depth_mm", depth - Math.min(typical, depth * 0.9));
  }
  bulge = Math.max(0.0, Math.min(bulge, depth));
  if (family === "conical" && bulge > 0) {
    tip = Math.min(inner, rec.num0("bottom_inner_diameter_mm", inner * (micro ? 0.36 : 0.25))) / 2;
    tipHigh = Math.min(tip, bulge * 0.5);
  }
  const collarHigh = Math.min(rec.opt("collar_height_mm") || 0.0, height * 0.3);
  const collar = collarHigh > 0 ? Math.max(outer, rec.num("collar_outer_diameter_mm", outer + 1.2)) : outer;
  const capTop = rec.opt("height_with_cap_mm");
  const rise = rec.opt("cap_projection_above_rim_mm");
  const capWidth = rec.opt("cap_outer_diameter_mm");
  const widest = rec.opt("outer_diameter_with_cap_mm");
  const across = rec.opt("width_with_hinge_mm");
  const capped = rec.flag("has_cap") || (capTop !== null && capTop > height) || (rise !== null && rise > 0);
  // How the cap closes: a lid on a hinge with a plug in the bore, a plug under a head, or a cup over the rim.
  let style = "";
  if (capped) {
    const kind = rec.word("cap_type");
    const hinge = rec.record["has_cap_hinge"];
    if (hinge === true) {
      style = "hinged";
    } else if (kind === "snap" && hinge !== false) {
      rec.assumed["has_cap_hinge"] = true;
      style = "hinged";
    } else if (kind === "push" || rec.word("thread_type") === "internal") {
      style = "plug";
    } else {
      style = "over";
    }
  }
  const septum = capped && rec.word("cap_type").slice(0, 6) === "septum";
  let top = height;
  if (capped) {
    if (capTop !== null && capTop > height) {
      top = capTop;
    } else if (rise !== null && rise > 0) {
      top = height + rise;
    } else {
      top = height + rec.standIn("cap_projection_above_rim_mm", style === "hinged" ? 2.0 : 3.0);
    }
  }
  let cap: number;
  if (capWidth !== null && capWidth > 0) {
    cap = capWidth;
  } else if (widest !== null && widest > outer) {
    cap = widest;
  } else if (style === "hinged" && across !== null && across > 0) {
    // The width across cap and hinge is known: the cap leaves room for the hinge.
    cap = rec.standIn("cap_outer_diameter_mm", Math.min(collar + 1.6, Math.max(outer, across - 1.0)));
  } else if (style === "hinged") {
    cap = rec.standIn("cap_outer_diameter_mm", collar + 1.6);
  } else if (style === "plug") {
    cap = rec.standIn("cap_outer_diameter_mm", collar);
  } else if (capped) {
    cap = rec.standIn("cap_outer_diameter_mm", collar + 2.4);
  } else {
    cap = outer;
  }
  let reach = cap / 2;
  if (style === "hinged") {
    if (across !== null && across > 0) {
      reach = across - cap / 2;
    } else {
      reach = rec.standIn("width_with_hinge_mm", cap + Math.max(2.0, outer * 0.45)) - cap / 2;
    }
    reach = Math.max(reach, cap / 2 + 1.0);
  }
  const s = Math.min(34.0, 380 / top, 200 / Math.max(outer, collar, cap, cap / 2 + reach));
  c.scale = s;
  const ro = outer / 2 * s;
  const ri = inner / 2 * s;
  const rt = collar / 2 * s;
  const rim = -height * s;
  const neck = rim + collarHigh * s;
  const low = -(height - depth) * s;
  const turn = low - bulge * s;
  const thick = -low; // of the floor
  // A shaped bottom too low to see is drawn flat, inside and outside alike.
  const drawn = bulge * s >= 0.5 ? family : "flat";
  c.plane(0, -Math.max(ro, rt) - 40, Math.max(ro, rt) + 40, "");
  const inside = tubeCup(0, rim, ri, turn, low, drawn, tip * s, tipHigh * s);
  const segs: Seg[] = [];
  if (collarHigh > 0) {
    segs.push([0, -rt, neck]);
    segs.push([0, -ro, neck]);
  }
  if (skirt > 0) {
    const ring = -skirt * s;
    const floor = Math.min(0.0, low + WALL * s);
    const under = floor - low;
    segs.push([0, -ro, 0]);
    segs.push([0, -ri, 0]);
    // The hollow under the tube ends a wall below the shaped bottom, or at the top of the skirt if that is lower.
    const edge = Math.min(Math.max(ring, turn + WALL * s), floor - tipHigh * s - under);
    const hollow = Math.max(ring, edge);
    segs.push([0, -ri, hollow]);
    segs.push(...tubeCup(0, hollow, ri, edge, floor, drawn, Math.min(tip * s + under, ri), tipHigh * s + under));
    segs.push([0, ri, 0]);
    segs.push([0, ro, 0]);
    segs.push([0, ro, neck]);
  } else {
    segs.push(...tubeCup(0, neck, ro, Math.max(neck, turn), 0, drawn, Math.min(tip * s + thick, ro), tipHigh * s + thick));
  }
  if (collarHigh > 0) {
    segs.push([0, rt, neck]);
    segs.push([0, rt, rim]);
  }
  segs.push([0, ri, rim]);
  segs.push(...reversed([-ri, rim], inside));
  c.path([-rt, rim], segs);
  if (capped) {
    const rc = cap / 2 * s;
    const up = -top * s;
    const dent = septum ? Math.min(ri, rc) * 0.45 : 0.0;
    if (style === "over") {
      const roof = Math.min(WALL * 1.2, (top - height) * 0.6) * s;
      const hang = Math.min(outer * 0.45 + 2.0, height * 0.2) * s;
      const pts: Point[] = [[-rc, rim + hang], [-rc, up]];
      if (dent > 0) {
        pts.push([-dent, up], [-dent, up + roof * 0.5], [dent, up + roof * 0.5], [dent, up]);
      }
      pts.push([rc, up], [rc, rim + hang], [rt, rim + hang], [rt, up + roof], [-rt, up + roof], [-rt, rim + hang]);
      c.poly(pts, "lid");
    } else if (style === "plug") {
      const plug = Math.min(inner * 0.6 + 1.0, depth * 0.25) * s;
      const pts: Point[] = [[-rc, rim], [-rc, up]];
      if (dent > 0) {
        pts.push([-dent, up], [-dent, up + (rim - up) * 0.5], [dent, up + (rim - up) * 0.5], [dent, up]);
      }
      pts.push([rc, up], [rc, rim], [ri, rim], [ri, rim + plug], [-ri, rim + plug], [-ri, rim]);
      c.poly(pts, "lid");
    } else {
      const plug = Math.min(inner * 0.45, depth * 0.15) * s;
      const wall = Math.min(0.7 * s, ri * 0.3);
      const band = Math.min(0.6, (top - height) * 0.5) * s;
      const xh = reach * s;
      const join = neck + (collarHigh > 0 ? 0.0 : 1.5 * s);
      c.poly([[-rc, rim], [-rc, up], [rc, up], [rc, rim], [ri, rim], [ri, rim + plug], [ri - wall, rim + plug],
              [ri - wall, rim], [-ri + wall, rim], [-ri + wall, rim + plug], [-ri, rim + plug], [-ri, rim]], "lid");
      c.poly([[rc, up], [xh, up], [xh, join + band], [ro, join + band], [ro, join], [xh - band, join],
              [xh - band, up + band], [rc, up + band]], "lid");
      c.h("width_with_hinge_mm", -rc, xh, up, up, "top");
    }
    c.h("cap_outer_diameter_mm", -rc, rc, up, up, "top");
    if (widest !== null) {
      const half = widest / 2 * s;
      c.h("outer_diameter_with_cap_mm", -half, half, up, up, "top");
    }
    c.v("cap_projection_above_rim_mm", up, rim, rc, rt, "right");
    c.v("height_with_cap_mm", up, 0, rc, ro, "right");
  }
  if (collarHigh > 0) {
    c.h("collar_outer_diameter_mm", -rt, rt, rim, rim, "top");
    c.v("collar_height_mm", rim, neck, -rt, -rt, "left");
  }
  c.h("inner_diameter_mm", -ri, ri, rim, rim, "top");
  c.h("outer_diameter_mm", -ro, ro, skirt > 0 || drawn === "flat" ? 0 : Math.max(neck, turn), 0, "bottom");
  if (drawn === "conical") {
    c.h("bottom_inner_diameter_mm", -tip * s, tip * s, low - tipHigh * s, low - tipHigh * s, "bottom");
  }
  c.v("height_mm", rim, 0, -rt, skirt > 0 || drawn === "flat" ? -ro : 0, "left");
  c.v("inner_depth_mm", rim, low, ri, 0, "left");
  if (family !== "flat") {
    c.v("bottom_transition_depth_mm", rim, turn, rt, ro, "right");
  }
  if (skirt > 0) {
    c.v("skirt_height_mm", -skirt * s, 0, ro, ro, "right");
  }
  c.caption = "Cut through the middle" + (capped ? ", cap closed" : "");
  return [c];
}

// Tube racks and tip boxes.

/** A rack or box from the front: a body on a flange that is `step` mm wider on each side. */
function base(c: Canvas, s: number, size: number, top: number, flange: number, step: number): void {
  if (flange > 0) {
    c.poly([[0, 0], [0, -flange * s], [step * s, -flange * s], [step * s, -top * s], [(size - step) * s, -top * s],
            [(size - step) * s, -flange * s], [size * s, -flange * s], [size * s, 0]]);
  } else {
    c.rect(0, -top * s, size * s, top * s);
  }
}

function gridTop(rec: Rec, pal: Readonly<Record<string, string>>, rack: boolean): Canvas[] {
  const c = new Canvas(rec, pal);
  const length = rec.num("length_mm", 127.76);
  const width = rec.num("width_mm", 85.48);
  const g = new Grid(rec, length, width);
  const s = Math.min(SPAN / length, 400 / width);
  c.scale = s;
  const room = Math.min(g.roomX(length), g.roomY(width));
  c.rrect(0, 0, length * s, width * s, Math.min(3.18, width * 0.1) * s, "flange");
  c.rect(1.5 * s, 1.5 * s, (length - 3) * s, (width - 3) * s);
  let shape = "circular";
  let a: number;
  let b: number;
  if (rack) {
    shape = rec.word("hole_shape") || "circular";
    a = rec.num("hole_opening_length_mm", room * 0.75);
    const across = rec.opt("hole_opening_width_mm");
    b = across !== null && across > 0 && shape === "rectangular" ? across : a;
  } else {
    a = b = rec.num("hole_diameter_mm", room * 0.7);
  }
  // Holes are drawn no wider than the room a position has, whatever the record says.
  a = Math.min(a, g.roomX(length) - 0.4);
  b = Math.min(b, g.roomY(width) - 0.4);
  const thin = g.roomX(length) * s >= 12 ? 1.0 : 0.6;
  let row = 0;
  while (row < g.rows) {
    let col = 0;
    while (col < g.columns) {
      const x = (g.x + col * g.columnPitch) * s;
      const y = (g.y + row * g.rowPitch) * s;
      if (!g.on(col, row, length, width)) {
        // nothing to draw
      } else if (shape === "circular") {
        c.circle(x, y, a / 2 * s, "cavity", thin);
      } else {
        c.rect(x - a / 2 * s, y - b / 2 * s, a * s, b * s, "cavity", thin);
      }
      col += 1;
    }
    row += 1;
  }
  gridLabels(c, g, s, 0, 0);
  gridDims(c, g, s, length, width, a / 2, b / 2);
  const last = (g.x + (g.columns - 1) * g.columnPitch) * s;
  const below = (g.y + (g.rows - 1) * g.rowPitch) * s;
  const key = rack ? "hole_opening_length_mm" : "hole_diameter_mm";
  c.h(key, last - a / 2 * s, last + a / 2 * s, g.y * s - b / 2 * s, g.y * s - b / 2 * s, "top");
  if (rack && shape === "rectangular") {
    c.v("hole_opening_width_mm", below - b / 2 * s, below + b / 2 * s, last + a / 2 * s, last + a / 2 * s, "right");
  }
  c.caption = "From above, row A at the back";
  return [c];
}

function rackCrossSection(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const length = rec.num("length_mm", 127.76);
  const width = rec.num("width_mm", 85.48);
  const height = rec.num("height_mm", 40.0);
  const g = new Grid(rec, length, width);
  const flange = Math.min(rec.num0("flange_height_mm", 2.41), height * 0.5);
  const hole = Math.min(rec.num("hole_opening_length_mm", g.roomX(length) * 0.75), g.roomX(length) - 0.2);
  const depth = Math.min(rec.num("hole_depth_mm", height * 0.8), height);
  const rim = rec.opt("seated_rim_z_mm");
  const cap = rec.opt("seated_cap_top_z_mm");
  const stands = rec.opt("tube_protrusion_mm");
  const lidded = rec.opt("lidded_height_mm");
  const tubeTop = cap !== null ? cap : (stands !== null ? height + stands : rim);
  const tubeRim = rim !== null ? rim : tubeTop;
  const highest = Math.max(height, tubeTop || 0.0, lidded || 0.0);
  const s = Math.min(SPAN / length, 330 / highest);
  c.scale = s;
  const size = length * s;
  const top = -height * s;
  c.plane(0, -60, size + 60);
  base(c, s, length, height, flange, 1.5);
  const floor = -(height - depth) * s;
  let i = 0;
  while (i < g.columns) {
    const x = (g.x + i * g.columnPitch) * s;
    if (x - hole / 2 * s > 1.5 * s && x + hole / 2 * s < size - 1.5 * s) {
      c.poly([[x - hole / 2 * s, top], [x - hole / 2 * s, floor], [x + hole / 2 * s, floor],
              [x + hole / 2 * s, top]], "cavity", 1.0, false, false);
    }
    i += 1;
  }
  const first = g.x * s;
  const last = (g.x + (g.columns - 1) * g.columnPitch) * s;
  if (tubeTop !== null && tubeRim !== null && tubeTop > height - depth) {
    // The reference tube, seated in the first position: it stands on the floor of its hole, on a cone as tall
    // as half its width, or as the tube itself where that is shorter.
    const half = (hole - 0.6) / 2 * s;
    const cone = Math.max(0.0, Math.min(half, floor + tubeRim * s));
    c.poly([[first - half, -tubeRim * s], [first - half, floor - cone], [first, floor], [first + half, floor - cone],
            [first + half, -tubeRim * s]], "cavity");
    if (tubeTop > tubeRim) {
      c.rect(first - half - 1.5, -tubeTop * s, 2 * half + 3, (tubeTop - tubeRim) * s + 5, "lid");
    }
    c.v("seated_rim_z_mm", -tubeRim * s, 0, first - half, 0, "left");
    c.v("seated_cap_top_z_mm", -tubeTop * s, 0, first - half, 0, "left");
    c.v("tube_protrusion_mm", -tubeTop * s, top, first + half, size, "right");
  }
  if (lidded !== null && lidded > height) {
    c.poly([[3.0, top + 14], [3.0, -lidded * s], [size - 3, -lidded * s], [size - 3, top + 14]], "none", 1.0, true,
           false);
  }
  const gripZ = rec.opt("default_grip_offset_mm");
  if (gripZ !== null && gripZ > 0 && gripZ < height) {
    const inset = gripZ > flange ? 1.5 * s : 0.0;
    grip(c, inset, size - inset, -gripZ * s);
    c.v("default_grip_offset_mm", -gripZ * s, 0, inset - 26, 0, "left");
  }
  c.h("hole_opening_length_mm", last - hole / 2 * s, last + hole / 2 * s, top, top, "top");
  c.h("a1_center_x_mm", 0, first, 0, top, "top", "left");
  c.h("length_mm", 0, size, 0, 0, "bottom");
  c.v("hole_depth_mm", top, floor, last + hole / 2 * s, size, "right");
  if (flange > 0) {
    c.v("flange_height_mm", -flange * s, 0, size, size, "right");
  }
  c.v("height_mm", top, 0, size - 1.5 * s, size, "right");
  if (lidded !== null && lidded > height) {
    c.v("lidded_height_mm", -lidded * s, 0, size - 3, size, "right");
  }
  c.caption = "Cut along the length through row A" + (
    lidded !== null && lidded > height ? ", lid dashed" : ""
  );
  return [c];
}

function boxCrossSection(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const length = rec.num("length_mm", 127.76);
  const width = rec.num("width_mm", 85.48);
  const g = new Grid(rec, length, width);
  const loaded = rec.opt("height_mm");
  const deckKnown = rec.opt("tip_deck_height_mm");
  const stands = rec.opt("tip_protrusion_mm");
  let deck: number;
  if (deckKnown !== null && deckKnown > 0) {
    deck = deckKnown;
  } else if (loaded !== null && stands !== null && loaded > stands) {
    deck = loaded - stands;
  } else {
    deck = rec.standIn("tip_deck_height_mm", loaded !== null && loaded > 0 ? loaded * 0.77 : 50.0);
  }
  let height: number;
  if (loaded !== null && loaded > deck) {
    height = loaded;
  } else if (stands !== null) {
    height = deck + stands;
  } else {
    height = deck + rec.standIn("tip_protrusion_mm", deck * 0.3);
  }
  const flange = Math.min(rec.num0("flange_height_mm", 2.41), deck * 0.5);
  const hole = Math.min(rec.num("hole_diameter_mm", g.roomX(length) * 0.7), g.roomX(length) - 0.4);
  const below = rec.opt("hole_depth_mm");
  const reach = Math.min(below !== null && below > 0 ? below : deck * 0.85, deck - WALL);
  const lidded = rec.opt("lidded_height_mm");
  let layers = 1;
  const pitch = rec.opt("layer_pitch_mm");
  if (rec.word("container_format") === "stacked_tips" && pitch !== null && pitch > 0) {
    layers = rec.count("tip_layer_count", 1, 12);
  }
  const highest = Math.max(height, lidded || 0.0);
  const s = Math.min(SPAN / length, 330 / highest);
  c.scale = s;
  const size = length * s;
  c.plane(0, -60, size + 60);
  const step = 1.5;
  const wall = 1.5;
  // The shell: walls, floor and the deck the tips hang from, with a hole at each position.
  const segs: Seg[] = [];
  const seated: number[] = [];
  if (flange > 0) {
    segs.push([0, 0, -flange * s]);
    segs.push([0, step * s, -flange * s]);
  }
  segs.push([0, step * s, -deck * s]);
  let i = 0;
  while (i < g.columns) {
    const x = (g.x + i * g.columnPitch) * s;
    if (x - hole / 2 * s > (step + wall) * s && x + hole / 2 * s < size - (step + wall) * s) {
      seated.push(x);
      segs.push([0, x - hole / 2 * s, -deck * s]);
      segs.push([0, x - hole / 2 * s, -(deck - wall) * s]);
      segs.push([0, x + hole / 2 * s, -(deck - wall) * s]);
      segs.push([0, x + hole / 2 * s, -deck * s]);
    }
    i += 1;
  }
  segs.push([0, (length - step) * s, -deck * s]);
  if (flange > 0) {
    segs.push([0, (length - step) * s, -flange * s]);
    segs.push([0, size, -flange * s]);
  }
  segs.push([0, size, 0]);
  c.path([0, 0], segs);
  c.rect(
    (step + wall) * s, -(deck - wall) * s, (length - 2 * step - 2 * wall) * s, (deck - 2 * wall) * s, "cavity", 1.0
  );
  // The deck and the height are the top layer's, so the other layers sit under it, lowest drawn first.
  let layer = layers - 1;
  while (layer >= 0) {
    const down = layer * (pitch !== null ? pitch : 0.0);
    const low = Math.min(reach, deck - down - WALL);
    for (const x of low > 0 ? seated : []) {
      const r = hole / 2 * s;
      if (layer > 0) {
        c.poly([[x - r - 6, -(deck - down) * s], [x + r + 6, -(deck - down) * s]], "none", 1.2, false, false);
      }
      c.poly([[x - r - 1.5, -(height - down) * s], [x + r + 1.5, -(height - down) * s], [x + r, -(deck - down) * s],
              [x + 1.2, -(deck - down - low) * s], [x - 1.2, -(deck - down - low) * s], [x - r, -(deck - down) * s]],
             "cavity", 0.8);
    }
    layer -= 1;
  }
  if (lidded !== null && lidded > height) {
    c.poly([[3.0, -deck * s + 14], [3.0, -lidded * s], [size - 3, -lidded * s], [size - 3, -deck * s + 14]], "none",
           1.0, true, false);
  }
  const gripZ = rec.opt("default_grip_offset_mm");
  if (gripZ !== null && gripZ > 0 && gripZ < deck) {
    const inset = gripZ > flange ? step * s : 0.0;
    grip(c, inset, size - inset, -gripZ * s);
    c.v("default_grip_offset_mm", -gripZ * s, 0, inset - 26, 0, "left");
  }
  const first = g.x * s;
  const last = (g.x + (g.columns - 1) * g.columnPitch) * s;
  c.h("hole_diameter_mm", last - hole / 2 * s, last + hole / 2 * s, -height * s, -height * s, "top");
  c.h("a1_center_x_mm", 0, first, 0, -height * s, "top", "left");
  c.h("length_mm", 0, size, 0, 0, "bottom");
  c.v("tip_protrusion_mm", -height * s, -deck * s, first, 0, "left");
  if (layers > 1 && pitch !== null && pitch < deck) {
    c.v("layer_pitch_mm", -deck * s, -(deck - pitch) * s, step * s, first - hole / 2 * s - 6, "left");
  }
  c.v("hole_depth_mm", -deck * s, -(deck - reach) * s, last, size, "right");
  if (flange > 0) {
    c.v("flange_height_mm", -flange * s, 0, size, size, "right");
  }
  c.v("tip_deck_height_mm", -deck * s, 0, size - step * s, size, "right");
  c.v("height_mm", -height * s, 0, last + hole / 2 * s, size, "right");
  if (lidded !== null && lidded > height) {
    c.v("lidded_height_mm", -lidded * s, 0, size - 3, size, "right");
  }
  c.caption = "Cut along the length through row A, tips seated" + (
    lidded !== null && lidded > height ? ", lid dashed" : ""
  );
  return [c];
}

// Pipette tips.

function tipCrossSection(rec: Rec, pal: Readonly<Record<string, string>>): Canvas[] {
  const c = new Canvas(rec, pal);
  const length = rec.num("length_mm", 50.0);
  const wide = rec.num("shaft_outer_diameter_mm", Math.max(4.0, Math.min(8.5, length * 0.09)));
  const bore = Math.min(wide - 0.2, rec.num("shaft_inner_diameter_mm", wide - 1.6));
  const narrow = Math.min(wide, rec.num("tip_outer_diameter_mm", Math.max(0.7, wide * 0.12)));
  const orifice = Math.min(narrow - 0.05, rec.num("tip_inner_diameter_mm", narrow * 0.55));
  const s = Math.min(40.0, 400 / length, 150 / wide);
  c.scale = s;
  const collar = Math.min(length * 0.16, wide * 2.2) * s;
  const end = length * s;
  for (const side of [-1, 1]) {
    c.poly([[side * wide / 2 * s, 0], [side * bore / 2 * s, 0], [side * bore / 2 * s * 0.92, collar],
            [side * orifice / 2 * s, end], [side * narrow / 2 * s, end], [side * wide / 2 * s * 0.95, collar]],
           "shade");
  }
  c.line(0, -12, 0, end + 12, "grey", "10 3 2 3");
  if (rec.flag("has_filter")) {
    const a = bore / 2 * s * 0.93;
    const b = bore / 2 * s * 0.9;
    c.poly([[-a, collar * 0.75], [a, collar * 0.75], [b, collar * 1.1], [-b, collar * 1.1]], "accent");
    c.note("has_filter", a * 0.5, collar * 0.92, wide / 2 * s + 46, collar * 0.92, "start");
  }
  c.h("shaft_inner_diameter_mm", -bore / 2 * s, bore / 2 * s, 0, 0, "top");
  c.h("shaft_outer_diameter_mm", -wide / 2 * s, wide / 2 * s, 0, 0, "top");
  c.h("tip_inner_diameter_mm", -orifice / 2 * s, orifice / 2 * s, end, end, "bottom");
  c.h("tip_outer_diameter_mm", -narrow / 2 * s, narrow / 2 * s, end, end, "bottom");
  c.v("length_mm", 0, end, -wide / 2 * s, -narrow / 2 * s, "left");
  const mounted = rec.opt("mounted_length_mm");
  if (mounted !== null && mounted > 0 && mounted <= length) {
    const datum = end - mounted * s;
    c.line(-wide / 2 * s - 22, datum, wide / 2 * s + 22, datum, "grey", "8 3 2 3");
    c.text(-wide / 2 * s - 26, datum + 4, "Head datum", "end", "grey");
    c.v("mounted_length_mm", datum, end, wide / 2 * s + 22, narrow / 2 * s, "right");
  }
  c.caption = "Cut through the middle, wide end up";
  return [c];
}

function render(slug: string, record: Readonly<Record<string, unknown>>, view: string,
                theme: string | Readonly<Record<string, string>>,
                assume: Readonly<Record<string, unknown>> | null): [string, string[]] {
  if (!Object.hasOwn(DRAWING_VIEWS, slug)) {
    throw new Error("Unknown labware type: " + slug);
  }
  const name = view !== "" ? view : DRAWING_VIEWS[slug]![0]!;
  if (!DRAWING_VIEWS[slug]!.includes(name)) {
    throw new Error("Unknown view of " + slug + ": " + name);
  }
  let pal: Record<string, string> = { ...THEMES["light"]! };
  if (typeof theme === "string") {
    if (!Object.hasOwn(THEMES, theme)) {
      throw new Error("Unknown theme: " + theme);
    }
    pal = { ...THEMES[theme]! };
  } else {
    for (const key of Object.keys(theme)) {
      pal[key] = theme[key]!;
    }
    if (Object.hasOwn(theme, "background") && !Object.hasOwn(theme, "cavity")) {
      pal["cavity"] = theme["background"]!;
    }
  }
  const rec = new Rec(slug, record, assume !== null ? assume : {});
  let caption = "";
  let panels: Canvas[];
  if (slug === "plate") {
    if (name === "top") {
      panels = plateTop(rec, pal);
    } else if (name === "front") {
      panels = plateSide(rec, pal, true);
    } else if (name === "side") {
      panels = plateSide(rec, pal, false);
    } else if (name === "cross-section") {
      panels = plateCrossSection(rec, pal);
    } else if (name === "well-cross-section") {
      panels = plateWell(rec, pal);
    } else {
      panels = plateStacked(rec, pal);
    }
  } else if (slug === "lid") {
    panels = name === "top" ? lidTop(rec, pal) : lidCrossSection(rec, pal);
  } else if (slug === "tube") {
    panels = tubeCrossSection(rec, pal);
  } else if (slug === "tube_rack") {
    panels = name === "top" ? gridTop(rec, pal, true) : rackCrossSection(rec, pal);
  } else if (slug === "pipette_tip") {
    panels = tipCrossSection(rec, pal);
  } else {
    panels = name === "top" ? gridTop(rec, pal, false) : boxCrossSection(rec, pal);
  }
  if (panels.length === 1) {
    caption = panels[0]!.caption + ".";
    panels[0]!.caption = "";
  } else {
    caption = "";
  }
  const item = record["name"];
  const title = TITLES[slug]! + (typeof item === "string" && item !== "" ? " " + item : "") + ": " + name;
  return [sheet(rec, pal, name, title, panels, caption), Object.keys(rec.assumed).sort()];
}

const TITLES: Readonly<Record<string, string>> = {
  plate: "Plate",
  lid: "Lid",
  tube: "Tube",
  tube_rack: "Tube rack",
  pipette_tip: "Pipette tip",
  pipette_tip_box: "Pipette tip box",
};

/** What `drawLabware` takes besides the record and the view. */
export interface DrawOptions {
  /** `light`, `dark`, or a mapping from the color roles in `THEMES` to replace in the light theme. */
  theme?: string | Readonly<Record<string, string>>;
  /**
   * Values to draw for fields the record leaves out, by key, in place of this module's typical ones.
   * The drawing still says that they were not published.
   */
  assume?: Readonly<Record<string, number>>;
}

/**
 * One view of a record as an SVG document.
 *
 * @param slug The labware type, such as `plate`.
 * @param record A definition from this package, or an object with the same keys.
 * @param view One of `DRAWING_VIEWS[slug]`. Empty for the first.
 * @param options `theme` and `assume`, see `DrawOptions`.
 */
export function drawLabware(slug: string, record: object, view = "", options: DrawOptions = {}): string {
  const theme = options.theme !== undefined ? options.theme : "light";
  const assume = options.assume !== undefined ? options.assume : null;
  return render(slug, record as Record<string, unknown>, view, theme, assume)[0];
}

/** Keys of the fields a typical value stands in for, in one view or, without `view`, in any of them. */
export function assumedFields(slug: string, record: object, view = ""): string[] {
  const keys: Record<string, boolean> = {};
  const views = Object.hasOwn(DRAWING_VIEWS, slug) ? DRAWING_VIEWS[slug]! : [];
  for (const name of view === "" ? views : [view]) {
    for (const key of render(slug, record as Record<string, unknown>, name, "light", null)[1]) {
      keys[key] = true;
    }
  }
  return Object.keys(keys).sort();
}

const LABELS: Record<string, Record<string, string>> = {
  plate: {
    length_mm: "Length",
    width_mm: "Width",
    height_mm: "Height",
    flange_height_mm: "Flange Height",
    flange_center_projection_length_mm: "Flange Center Projection Length",
    flange_center_projection_height_mm: "Flange Center Projection Height",
    lidded_height_mm: "Lidded Height",
    well_bottom_clearance_mm: "Well Bottom Clearance",
    skirt_type: "Skirt Type",
    semi_skirt_drop_mm: "Semi-Skirt Drop",
    top_of_flange_length_mm: "Top of Flange Length",
    top_of_flange_width_mm: "Top of Flange Width",
    skirt_above_flange_length_mm: "Skirt Above Flange Length",
    skirt_above_flange_width_mm: "Skirt Above Flange Width",
    top_of_plate_length_mm: "Top of Plate Length",
    top_of_plate_width_mm: "Top of Plate Width",
    deck_thickness_mm: "Deck Thickness",
    rows: "Rows",
    columns: "Columns",
    a1_center_x_mm: "A1 Center X",
    a1_center_y_mm: "A1 Center Y",
    row_pitch_mm: "Row Pitch",
    column_pitch_mm: "Column Pitch",
    well_opening_shape: "Well Opening Shape",
    well_length_mm: "Well Length",
    well_width_mm: "Well Width",
    well_opening_corner_radius_mm: "Well Opening Corner Radius",
    well_depth_mm: "Well Depth",
    well_bottom_shape: "Well Bottom Shape",
    well_bottom_edge_length_mm: "Well Bottom Edge Length",
    well_bottom_edge_width_mm: "Well Bottom Edge Width",
    well_bottom_transition_depth_mm: "Well Bottom Transition Depth",
    well_bottom_fillet_radius_mm: "Well Bottom Fillet Radius",
    well_bottom_thickness_um: "Well Bottom Thickness",
    well_wall_thickness_mm: "Well Wall Thickness",
    well_bottom_elevation_mm: "Well Bottom Elevation",
    floor_feature_shape: "Floor Feature Shape",
    floor_rows: "Floor Rows",
    floor_columns: "Floor Columns",
    floor_first_center_x_mm: "Floor First Center X",
    floor_first_center_y_mm: "Floor First Center Y",
    floor_row_pitch_mm: "Floor Row Pitch",
    floor_column_pitch_mm: "Floor Column Pitch",
    stack_pitch_mm: "Stack Pitch",
    lidded_stack_pitch_mm: "Lidded Stack Pitch",
    default_grip_offset_mm: "Default Grip Offset",
    default_lid_grip_offset_mm: "Default Lid Grip Offset",
    nw_corner_notch: "NW Corner Notch",
    ne_corner_notch: "NE Corner Notch",
    sw_corner_notch: "SW Corner Notch",
    se_corner_notch: "SE Corner Notch",
    notch_depth_mm: "Notch Depth",
    well_chimney_height_mm: "Well Chimney Height",
    well_chimney_thickness_mm: "Well Chimney Thickness",
    perimeter_wall_height_mm: "Perimeter Wall Height",
    perimeter_wall_thickness_mm: "Perimeter Wall Thickness",
  },
  lid: {
    length_mm: "Length",
    width_mm: "Width",
    height_mm: "Height",
    inner_length_mm: "Inner Length",
    inner_width_mm: "Inner Width",
    inner_depth_mm: "Inner Depth",
    stack_pitch_mm: "Stack Pitch",
    default_grip_offset_mm: "Default Grip Offset",
    nw_corner_notch: "NW Corner Notch",
    ne_corner_notch: "NE Corner Notch",
    sw_corner_notch: "SW Corner Notch",
    se_corner_notch: "SE Corner Notch",
    notch_depth_mm: "Notch Depth",
  },
  tube: {
    height_mm: "Height",
    height_with_cap_mm: "Height With Cap",
    outer_diameter_mm: "Outer Diameter",
    outer_diameter_with_cap_mm: "Outer Diameter With Cap",
    inner_diameter_mm: "Inner Diameter",
    inner_depth_mm: "Inner Depth",
    bottom_transition_depth_mm: "Bottom Transition Depth",
    bottom_inner_diameter_mm: "Bottom Inner Diameter",
    skirt_height_mm: "Skirt Height",
    bottom_shape: "Bottom Shape",
    collar_height_mm: "Collar Height",
    collar_outer_diameter_mm: "Collar Outer Diameter",
    has_cap: "Has Cap",
    has_cap_hinge: "Cap Hinge",
    cap_projection_above_rim_mm: "Cap Projection Above Rim",
    cap_outer_diameter_mm: "Cap Outer Diameter",
    width_with_hinge_mm: "Width With Hinge",
  },
  tube_rack: {
    length_mm: "Length",
    width_mm: "Width",
    height_mm: "Height",
    flange_height_mm: "Flange Height",
    stack_pitch_mm: "Stack Pitch",
    lidded_height_mm: "Lidded Height",
    rows: "Rows",
    columns: "Columns",
    a1_center_x_mm: "A1 Center X",
    a1_center_y_mm: "A1 Center Y",
    row_pitch_mm: "Row Pitch",
    column_pitch_mm: "Column Pitch",
    hole_shape: "Hole Shape",
    hole_opening_length_mm: "Hole Opening Length",
    hole_opening_width_mm: "Hole Opening Width",
    hole_depth_mm: "Hole Depth",
    tube_protrusion_mm: "Tube Protrusion",
    seated_rim_z_mm: "Seated Rim Z",
    seated_cap_top_z_mm: "Seated Cap Top Z",
    default_grip_offset_mm: "Default Grip Offset",
  },
  pipette_tip: {
    length_mm: "Length",
    mounted_length_mm: "Mounted Length",
    shaft_outer_diameter_mm: "Shaft Outer Diameter",
    shaft_inner_diameter_mm: "Shaft Inner Diameter",
    tip_outer_diameter_mm: "Tip Outer Diameter",
    tip_inner_diameter_mm: "Tip Inner Diameter",
    has_filter: "Has Filter",
  },
  pipette_tip_box: {
    container_format: "Container Format",
    tip_layer_count: "Tip Layer Count",
    length_mm: "Length",
    width_mm: "Width",
    tip_deck_height_mm: "Tip Deck Height",
    height_mm: "Height",
    lidded_height_mm: "Lidded Height",
    flange_height_mm: "Flange Height",
    stack_pitch_mm: "Stack Pitch",
    layer_pitch_mm: "Layer Pitch",
    rows: "Rows",
    columns: "Columns",
    a1_center_x_mm: "A1 Center X",
    a1_center_y_mm: "A1 Center Y",
    row_pitch_mm: "Row Pitch",
    column_pitch_mm: "Column Pitch",
    hole_diameter_mm: "Hole Diameter",
    hole_depth_mm: "Hole Depth",
    tip_protrusion_mm: "Tip Protrusion",
    default_grip_offset_mm: "Default Grip Offset",
  },
};
