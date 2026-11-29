import React, { useState, useEffect } from 'react';
import {
  FiSave, FiSliders, FiLoader, FiMail, FiMapPin, FiPhone as FiPhoneIcon,
  FiTruck, FiCheckCircle, FiRefreshCw,
} from 'react-icons/fi';
import { useDispatch } from 'react-redux';
import toast from 'react-hot-toast';
import api from '../../services/api';
import { fetchSettings } from '../../store/settingsSlice';

// ─── Main SettingsPage ───
const SettingsPage = () => {
  const dispatch = useDispatch();
  const [settings, setSettings] = useState(null);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    loadSettings();
  }, []);

  const loadSettings = async () => {
    try {
      setLoading(true);
      const { data } = await api.get('/settings');
      setSettings(data.data);
    } catch (error) {
      toast.error('Không thể tải cài đặt');
    } finally {
      setLoading(false);
    }
  };

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;
    setSettings((prev) => ({
      ...prev,
      [name]: type === 'checkbox' ? checked : type === 'number' ? Number(value) : value,
    }));
  };

  const handleSave = async (e) => {
    e.preventDefault();
    try {
      setSaving(true);
      const { data } = await api.put('/settings', settings);
      setSettings(data.data);
      dispatch(fetchSettings());
      toast.success('Đã lưu cài đặt thành công');
    } catch (error) {
      toast.error(error.response?.data?.message || 'Lỗi khi lưu cài đặt');
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <div className="flex justify-center items-center py-32">
        <div className="relative">
          <FiLoader className="animate-spin text-3xl text-primary-600" />
          <div className="absolute inset-0 animate-ping rounded-full border-2 border-primary-200 opacity-20" />
        </div>
      </div>
    );
  }

  if (!settings) {
    return (
      <div className="flex flex-col items-center justify-center py-24 text-ink-secondary">
        <FiSliders className="text-4xl mb-3 text-gray-300" />
        <p className="font-medium">Không thể tải cài đặt</p>
      </div>
    );
  }

  return (
    <div className="animate-fade-in space-y-6 max-w-4xl">
      {/* Header */}
      <div className="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <h2 className="text-2xl font-bold text-ink tracking-tight">Cài đặt</h2>
        </div>
        <div className="flex items-center space-x-2">
          <button onClick={loadSettings} className="btn-ghost btn-sm flex items-center space-x-1.5">
            <FiRefreshCw className="text-xs" /> <span>Tải lại</span>
          </button>
        </div>
      </div>

      {/* ═══════════════ SYSTEM SETTINGS FORM ═══════════════ */}
      <div className="card-double-bezel">
        <div className="card-inner space-y-8">
          <form onSubmit={handleSave} className="space-y-8">
            {/* General */}
            <div>
              <h3 className="font-semibold text-ink mb-5 flex items-center space-x-2 pb-3 border-b border-gray-100">
                <FiSliders className="text-primary-600" />
                <span>Cài đặt chung</span>
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-ink-secondary mb-1.5">Tên website</label>
                  <input type="text" name="siteName" value={settings.siteName} onChange={handleChange} className="input-premium" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-ink-secondary mb-1.5">Số SP mỗi trang</label>
                  <input type="number" name="itemsPerPage" value={settings.itemsPerPage} onChange={handleChange} className="input-premium w-32" min={1} />
                </div>
              </div>
              <div className="mt-4">
                <label className="block text-sm font-medium text-ink-secondary mb-1.5">Mô tả</label>
                <textarea name="siteDescription" value={settings.siteDescription} onChange={handleChange} className="input-premium" rows={2} />
              </div>
            </div>

            {/* Shipping */}
            <div>
              <h3 className="font-semibold text-ink mb-5 flex items-center space-x-2 pb-3 border-b border-gray-100">
                <FiTruck className="text-primary-600" />
                <span>Vận chuyển</span>
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-ink-secondary mb-1.5">Miễn phí ship cho đơn trên (₫)</label>
                  <input type="number" name="freeShippingThreshold" value={settings.freeShippingThreshold} onChange={handleChange} className="input-premium" />
                </div>
                <div>
                  <label className="block text-sm font-medium text-ink-secondary mb-1.5">Phí ship mặc định (₫)</label>
                  <input type="number" name="shippingFee" value={settings.shippingFee} onChange={handleChange} className="input-premium" />
                </div>
              </div>
            </div>

            {/* Contact */}
            <div>
              <h3 className="font-semibold text-ink mb-5 flex items-center space-x-2 pb-3 border-b border-gray-100">
                <FiMail className="text-primary-600" />
                <span>Thông tin liên hệ</span>
              </h3>
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-ink-secondary mb-1.5">Email</label>
                  <div className="relative group">
                    <FiMail className="absolute left-3.5 top-1/2 -translate-y-1/2 text-gray-400 group-focus-within:text-primary-500 transition-colors" />
                    <input type="email" name="siteContactEmail" value={settings.siteContactEmail} onChange={handleChange} className="input-premium pl-10" />
                  </div>
                </div>
                <div>
                  <label className="block text-sm font-medium text-ink-secondary mb-1.5">Số điện thoại</label>
                  <div className="relative group">
                    <FiPhoneIcon className="absolute left-3.5 top-1/2 -translate-y-1/2 text-gray-400 group-focus-within:text-primary-500 transition-colors" />
                    <input type="text" name="siteContactPhone" value={settings.siteContactPhone} onChange={handleChange} className="input-premium pl-10" />
                  </div>
                </div>
              </div>
              <div className="mt-4">
                <label className="block text-sm font-medium text-ink-secondary mb-1.5">Địa chỉ</label>
                <div className="relative group">
                  <FiMapPin className="absolute left-3.5 top-3 text-gray-400 group-focus-within:text-primary-500 transition-colors" />
                  <input type="text" name="siteContactAddress" value={settings.siteContactAddress} onChange={handleChange} className="input-premium pl-10" />
                </div>
              </div>
            </div>

            {/* Save Button */}
            <div className="pt-4 border-t border-gray-100 flex items-center justify-between">
              <p className="text-xs text-ink-tertiary">
                <FiCheckCircle className="inline mr-1 text-emerald-500" />
                Cài đặt được lưu vào database
              </p>
              <button type="submit" disabled={saving} className="btn-primary inline-flex items-center space-x-2 disabled:opacity-60 px-6 py-2.5">
                {saving ? <FiLoader className="animate-spin" /> : <FiSave />}
                <span>{saving ? 'Đang lưu...' : 'Lưu cài đặt'}</span>
              </button>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
};

export default SettingsPage;
