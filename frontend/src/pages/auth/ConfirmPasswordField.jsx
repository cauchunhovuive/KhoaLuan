import React, { useLayoutEffect, useRef, useState } from 'react';
import { FiLock } from 'react-icons/fi';

const ConfirmPasswordField = ({ password }) => {
  const [confirmation, setConfirmation] = useState('');
  const inputRef = useRef(null);

  useLayoutEffect(() => {
    const mismatch = confirmation.length > 0 && confirmation !== password;
    inputRef.current.setCustomValidity(mismatch ? 'Mật khẩu nhập lại chưa khớp.' : '');
  }, [confirmation, password]);

  return (
    <div>
      <label htmlFor="confirmPassword" className="block text-sm font-medium text-ink-secondary mb-1.5">
        Nhập lại mật khẩu *
      </label>
      <div className="relative group">
        <FiLock className="absolute left-3.5 top-1/2 -translate-y-1/2 text-gray-400 group-focus-within:text-primary-500 transition-colors" />
        <input ref={inputRef} id="confirmPassword" name="confirmPassword" type="password"
          autoComplete="new-password" required value={confirmation}
          onChange={(event) => setConfirmation(event.target.value)}
          placeholder="Nhập lại mật khẩu" className="input-field pl-10" />
      </div>
    </div>
  );
};

export default ConfirmPasswordField;
