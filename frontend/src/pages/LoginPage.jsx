import InputField from "../components/InputField";
import Button from "../components/Button";
import IconButton from "../components/IconButton";
import emailIcon from "../assets/icons/email-997A93.svg";
import lockIcon from "../assets/icons/lock-997A93.svg";
import backIcon from "../assets/icons/back-arrow-997A93.svg";
import helpIcon from "../assets/icons/help-997A93.svg";
import "./LoginPage.css";
import TextButton from "../components/TextButton";

export default function LoginPage() {
  return (
    <div className="login-page">
      <p className="login-greeting">welcome back</p>
      <IconButton icon={backIcon} label="Back" position="left" />
      <IconButton icon={helpIcon} label="Help" position="right" />
      <InputField icon={emailIcon} type="email" placeholder="Email" />
      <div className="password-group">
        <InputField icon={lockIcon} type="password" placeholder="Password" />
        <TextButton>Forgot password?</TextButton>
      </div>
      <Button>LOGIN</Button>
      <TextButton>or create a profile</TextButton>
    </div>
  );
}