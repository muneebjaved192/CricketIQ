export default function FormSelect({ label, name, value, onChange, options, placeholder, disabled }) {
  return (
    <label className="form-field">
      <span>{label}</span>

      <select name={name} value={value} onChange={onChange} disabled={disabled}>
        {placeholder && <option value="">{placeholder}</option>}

        {options.map((option) => {
          const item = typeof option === "string" ? { value: option, label: option } : option;

          return (
            <option key={item.value} value={item.value}>
              {item.label}
            </option>
          );
        })}
      </select>
    </label>
  );
}
