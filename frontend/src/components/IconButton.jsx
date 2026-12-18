import "./IconButton.css";

export default function IconButton({ icon, label, position }) {
  return (
    <button className={`icon-button icon-button-${position}`}>
      <img src={icon} alt={label} />
    </button>
  );
}