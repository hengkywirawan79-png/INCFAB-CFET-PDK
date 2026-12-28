// Minimal RTL smoke-test design; synthesis mapping depends on a usable cell library.
module incfab_inverter (
    input  wire a,
    output wire y
);
    assign y = ~a;
endmodule
