"""Gestión de credenciales y URLs."""
import streamlit as st


class ConfiguracionCredenciales:
    """Gestión de credenciales desde Streamlit secrets."""
    
    def __init__(self):
        try:
            self.redcap_usuario = st.secrets["redcap_username"]
            self.redcap_password = st.secrets["redcap_password"]
            self.email_remitente = st.secrets["email_sender"]
            self.email_password = st.secrets["email_password"]
        except Exception as e:
            st.error("Error al cargar credenciales desde secrets")
            st.stop()
    
    def obtener_credenciales_redcap(self):
        """Retorna credenciales de RedCap."""
        return self.redcap_usuario, self.redcap_password
    
    def obtener_credenciales_email(self):
        """Retorna credenciales de email."""
        return self.email_remitente, self.email_password


class ConfiguracionURL:
    """URLs y endpoints de RedCap."""
    
    # Si REDCap se actualiza de versión o cambia el proyecto, cambiar solo estas líneas
    BASE_URL = "https://redcap.prisma.org.pe/redcap_v16.1.7"
    PID = 16
    
    @staticmethod
    def url_login():
        """URL de login (muestra el formulario y luego entra al proyecto)."""
        return f"{ConfiguracionURL.BASE_URL}/DataEntry/record_home.php?pid={ConfiguracionURL.PID}"
    
    @staticmethod
    def url_laboratorio(record_id):
        """URL del formulario de laboratorio con códigos de barras."""
        return (
            f"{ConfiguracionURL.BASE_URL}/DataEntry/index.php?"
            f"pid={ConfiguracionURL.PID}&id={record_id}&page=laboratorio&event_id=59&instance=1"
        )
