"""Content-based nearest-neighbour retrieval over curated plant profiles."""
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Plant:
    name: str
    climate: str
    light: str
    care: str
    aliases: tuple = ()


CATALOGUE = (
    Plant("Basil", "warm", "sun", "Use a draining pot. Water when the surface starts drying and pinch stem tips."),
    Plant("Chilli pepper", "warm", "sun", "Keep soil evenly moist. Support stems once fruit forms.", ("chilli", "chili", "pepper")),
    Plant("Cherry tomato", "warm", "sun", "Give roots a large container, add a stake and water consistently.", ("tomato", "tomatoes")),
    Plant("Bush bean", "warm", "sun", "Sow directly in well-drained soil and keep moisture steady as pods form.", ("beans",)),
    Plant("Mint", "mild", "partial", "Grow in a separate pot to contain spreading roots. Keep soil lightly moist.", ("pudina",)),
    Plant("Parsley", "mild", "partial", "Use a deep pot with drainage. Keep the mix slightly moist."),
    Plant("Chives", "mild", "sun", "Water when the surface dries and cut leaves above the base."),
    Plant("Coriander", "cool", "sun", "Sow directly into a deep pot. Keep soil lightly moist and avoid intense afternoon heat.", ("cilantro", "dhania")),
    Plant("Radish", "cool", "sun", "Thin seedlings early and maintain even moisture for root growth."),
    Plant("Lettuce", "cool", "partial", "Keep the root zone moist. Pick outer leaves as needed."),
    Plant("Spinach", "cool", "partial", "Keep soil evenly moist. Harvest before the plant sends up a flower stalk.", ("palak",)),
    Plant("Spider plant", "indoor", "indirect", "Use a pot with drainage. Let the surface dry slightly between waterings."),
    Plant("Pothos", "indoor", "indirect", "Let the top layer dry between waterings. Trim trailing stems to shape.", ("money plant",)),
    Plant("Boston fern", "indoor", "indirect", "Keep the potting mix lightly moist and provide humidity."),
)

HEAT = {"cool": 0, "mild": 1, "warm": 2}
LIGHT = {"partial": 0, "sun": 1, "indirect": 0}


def conditions(space, preference, latitude, forecast, month):
    if space == "Indoor":
        return "indoor", "Indoor conditions"
    if preference != "auto":
        return preference, "Your temperature preference"
    if forecast:
        low, high = forecast
        band = "cool" if low < 10 or high < 18 else "warm" if low >= 15 and high >= 24 else "mild"
        return band, f"Seven-day forecast: {low:.0f} to {high:.0f} °C"
    if latitude is None:
        return None, "No area selected. Showing general ideas."
    if abs(latitude) < 23.5:
        return "warm", "Tropical latitude estimate"
    local_month = month if latitude > 0 else (month + 5) % 12 + 1
    if local_month in (12, 1, 2):
        return "cool", "Winter latitude estimate"
    if local_month in (6, 7, 8):
        return "warm", "Summer latitude estimate"
    return "mild", "Spring or autumn latitude estimate"


def suggest(space, light, preference, latitude, trends, forecast=None, month=None):
    band, basis = conditions(space, preference, latitude, forecast, month or date.today().month)
    local = {name.strip().casefold() for name in trends}
    candidates = []
    for plant in CATALOGUE:
        indoor = plant.climate == "indoor"
        if indoor != (space == "Indoor"):
            continue
        nearby = bool(local.intersection((plant.name.casefold(), *plant.aliases)))
        if not indoor and light == "partial" and plant.light == "sun":
            continue
        heat_gap = 0 if not band or indoor else abs(HEAT[band] - HEAT[plant.climate])
        if heat_gap > 1 or (band == "cool" and plant.climate == "warm"):
            continue
        if forecast and not indoor and (forecast[0] <= 0 or
                (forecast[0] < 10 and plant.climate == "warm") or
                (forecast[1] >= 32 and plant.climate == "cool")):
            continue
        # Weighted squared distance from the requested growing conditions.
        light_gap = LIGHT[light] - LIGHT[plant.light]
        distance = 3 * heat_gap**2 + light_gap**2 + 2 * int(not nearby)
        exposure = {"sun": "Full sun", "partial": "Part sun", "indirect": "Bright indirect light"}
        reasons = [exposure[plant.light], plant.climate.capitalize() + (" season" if not indoor else "")]
        if nearby:
            reasons.append("Popular nearby")
        care = plant.care
        if space == "Balcony":
            care += " Check the container more often on windy days."
        candidates.append((distance, dict(name=plant.name, reasons=reasons, care=care)))
    candidates.sort(key=lambda row: row[0])
    return dict(band=band, basis=basis, suggestions=[item for _, item in candidates[:4]])
