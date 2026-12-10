import { mkdir, readFile, writeFile } from "node:fs/promises";
import { join } from "node:path";
import { createOpenSCAD } from "openscad-wasm-prebuilt";

const [output = "build/tamping-station-a/v1", footPadDiameter] = process.argv.slice(2);
const source = await readFile(new URL("./station.scad", import.meta.url), "utf8");
const parts = footPadDiameter ? ["tray"] : ["tray", "cradle", "seat_blank"];
if (footPadDiameter && (!Number.isFinite(Number(footPadDiameter)) || Number(footPadDiameter) <= 0)) {
  throw new Error("Foot-pad diameter must be a positive number");
}
await mkdir(output, { recursive: true });

for (const part of parts) {
  const openscad = await createOpenSCAD({
    noInitialRun: true,
    print: console.log,
    printErr: console.error,
  });
  const instance = openscad.getInstance();
  instance.FS.writeFile("/station.scad", source);
  const args = ["/station.scad", "-D", `part="${part}"`, "-o", "/part.stl"];
  if (footPadDiameter) args.push("-D", `foot_pad_d=${Number(footPadDiameter)}`);
  instance.callMain(args);
  await writeFile(join(output, `${part}.stl`), instance.FS.readFile("/part.stl"));
}
