import './InputField.css'

export default function InputField({icon, type, placeholder}) {
  return ( 
    <div className='input-field'>
      <img src={icon} alt="" />
      <input type={type}
      placeholder={placeholder}/>
    </div>
  )
}