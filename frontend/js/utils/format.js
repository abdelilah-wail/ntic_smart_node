/**
 * Formatting and validation helpers.
 */

const CARD_PATTERN = /^[A-Z0-9-]{1,32}$/;

export function formatTime(isoString) {
  if (!isoString) {
    return "—";
  }
  const date = new Date(isoString);
  if (Number.isNaN(date.getTime())) {
    return String(isoString);
  }
  return date.toLocaleTimeString("fr-FR", {
    hour: "2-digit",
    minute: "2-digit",
    second: "2-digit",
  });
}

export function validateCardId(rawValue) {
  const normalized = String(rawValue ?? "").trim().toUpperCase();
  if (!normalized) {
    return { valid: false, value: "", error: "Veuillez saisir un identifiant de carte." };
  }
  if (normalized.length > 32) {
    return { valid: false, value: normalized, error: "Maximum 32 caractères autorisés." };
  }
  if (!CARD_PATTERN.test(normalized)) {
    return {
      valid: false,
      value: normalized,
      error: "Utilisez uniquement des lettres, chiffres ou tirets (-).",
    };
  }
  return { valid: true, value: normalized, error: "" };
}

export function translateEventType(type) {
  switch (type) {
    case "state_changed":
      return "État";
    case "access":
      return "Accès";
    case "door":
      return "Porte";
    case "tamper":
      return "Arrachement";
    default:
      return type;
  }
}
