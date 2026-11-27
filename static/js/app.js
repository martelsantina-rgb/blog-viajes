// Scripts propios de Bitácora de Viajes

document.addEventListener("DOMContentLoaded", () => {
  // Cierra solos los mensajes de éxito después de 5 segundos.
  document.querySelectorAll(".alert-success").forEach((alerta) => {
    setTimeout(() => {
      bootstrap.Alert.getOrCreateInstance(alerta).close();
    }, 5000);
  });

  // Muestra una vista previa de la imagen elegida antes de subirla.
  document.querySelectorAll('input[type="file"][accept^="image"]').forEach((input) => {
    input.addEventListener("change", () => {
      const archivo = input.files[0];
      if (!archivo) return;
      let preview = input.parentElement.querySelector(".preview-imagen");
      if (!preview) {
        preview = document.createElement("img");
        preview.className = "preview-imagen img-thumbnail mt-2";
        preview.style.maxHeight = "180px";
        input.after(preview);
      }
      preview.src = URL.createObjectURL(archivo);
    });
  });
});
