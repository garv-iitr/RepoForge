export const getNodeStyle = (
  filename: string,
  loc: number,
  selected: boolean,
) => {
  const ext = filename.split(".").pop()?.toLowerCase();
  let hue = 0;
  let saturation = 0;

  if (["py"].includes(ext || "")) {
    hue = 210;
    saturation = 75;
  } else if (["cpp", "c", "h"].includes(ext || "")) {
    hue = 45;
    saturation = 85;
  } else if (["js", "jsx", "ts", "tsx"].includes(ext || "")) {
    hue = 330;
    saturation = 75;
  } else {
    hue = 0;
    saturation = 0;
  }

  const clampedLoc = Math.min(loc, 500);
  const lightness = 95 - (clampedLoc / 500) * 35;

  const bgColor = `hsl(${hue}, ${saturation}%, ${lightness}%)`;
  const baseBorderColor = `hsl(${hue}, ${saturation}%, ${lightness - 25}%)`;
  const borderColor = selected ? "#c0ca37" : baseBorderColor;
  const textColor = lightness < 65 ? "#fff" : "#222";

  return { bgColor, borderColor, textColor };
};
