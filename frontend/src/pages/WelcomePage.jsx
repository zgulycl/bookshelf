import Button from "../components/Button";
import "./WelcomePage.css";
import helpIcon from '../assets/icons/help-997A93.svg'
import IconButton from "../components/IconButton";

export default function WelcomePage() {
  return (
    <div className="welcome-page" >
      <IconButton icon={helpIcon} label="Help" position="right" />
      <Button variant="secondary">JOIN</Button>
      <Button>LOGIN</Button>
    </div>
  );
}